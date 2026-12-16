"""Cooperative, local file-scope ownership for roadmap tooling.

Locks are OS-owned handles, not expiring timestamps. A dead process releases
its locks automatically; retained lock files are never unlinked or stolen.
All cooperating processes must use the same local registry and repository ID.
This is not a distributed GitHub branch lock or a protection from hostile
writers with access to the registry.
"""
from contextlib import contextmanager, ExitStack
from pathlib import Path, PurePosixPath
import hashlib
import json
import os
import re
import stat
import time
import unicodedata

MAX_FILES = 256
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", re.ASCII)


class LeaseBusy(RuntimeError):
    pass


def key(repo, path):
    if not isinstance(repo, str) or not REPO.fullmatch(repo):
        raise ValueError("expected owner/repository identity")
    if not isinstance(path, str) or not 1 <= len(path) <= 1024:
        raise ValueError("invalid file scope")
    parts = path.split("/")
    if any(not p or p in (".", "..") or p.endswith((" ", ".")) for p in parts) or any(
        c in path for c in '\\:*?"<>|' 
    ) or any(ord(c) < 32 or ord(c) == 127 for c in path):
        raise ValueError("file scope must be canonical relative Git path")
    # Conservative Windows collision policy for cross-platform consumers.
    identity = repo.casefold() + "\\0" + unicodedata.normalize("NFC", path).casefold()
    return hashlib.sha256(identity.encode("utf-8")).hexdigest()


def try_lock(handle):
    if os.name == "nt":
        import msvcrt
        handle.seek(0)
        try:
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError as exc:
            if exc.errno not in (13, 36) and getattr(exc, "winerror", None) not in (33, 158):
                raise
            return False
    else:
        import fcntl
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return False
    return True


@contextmanager
def file_scope_lease(registry, repo, paths, *, wait_seconds=0):
    if not isinstance(wait_seconds, (int, float)) or not 0 <= wait_seconds <= 60:
        raise ValueError("lease wait must be 0..60 seconds")
    raw = list(paths)
    if not 1 <= len(raw) <= MAX_FILES:
        raise ValueError("lease file count outside budget")
    identities = sorted({key(repo, path) for path in raw})
    directory = Path(registry).resolve()
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    deadline = time.monotonic() + wait_seconds
    with ExitStack() as stack:
        # Fixed global order prevents deadlock for overlapping sets.
        for identity in identities:
            path = directory / (identity + ".lease")
            flags = os.O_RDWR | os.O_CREAT | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
            if path.is_symlink():
                raise ValueError("symlink lease file refused")
            fd = os.open(path, flags, 0o600)
            handle = stack.enter_context(os.fdopen(fd, "r+b", buffering=0))
            if not stat.S_ISREG(os.fstat(handle.fileno()).st_mode):
                raise ValueError("nonregular lease file")
            while not try_lock(handle):
                if time.monotonic() >= deadline:
                    raise LeaseBusy("overlapping file scope is already owned")
                time.sleep(min(.05, max(0., deadline-time.monotonic())))
            # Metadata is informational only; never used to break a lock.
            # Reserve byte zero for the Windows range lock.
            handle.seek(1)
            handle.write(json.dumps({"pid": os.getpid(), "repository": repo,
                                      "key": identity, "acquired_unix": time.time()},
                                     separators=(",", ":")).encode("utf-8"))
            handle.truncate()
        yield tuple(identities)
