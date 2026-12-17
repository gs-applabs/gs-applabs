"""Read-only, exact Git revision keyboard ownership candidate inventory.

This is a lexical audit aid, not proof of shortcut safety or an input hook.
Use a full local clone and pinned commit after branch_preflight.py.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import sys

PATTERNS = {
    "global_registration": r"RegisterHotKey|UnregisterHotKey|WM_HOTKEY|globalShortcut|HotkeyRegistrar|RegisterGlobalHotkey|GlobalHotkey|HotkeyManager",
    "native_input": r"SetWindowsHookEx|WH_KEYBOARD|WH_GETMESSAGE|RegisterRawInputDevices|WM_INPUT|GetAsyncKeyState|GetKeyState|SendInput|keybd_event|LowLevelKeyboard",
    "external_remap": r"AutoHotkey|RegisterShortcut|keyboard\.add_hotkey|keyboard\.hook|pynput|keybinding|keyboardManager|KeyboardManager",
    "local_binding": r"ProcessCmdKey|PreviewKeyDown|KeyBinding|InputBindings|KeyDown|KeyUp|keydown|keyup|before-input-event|accelerator|ShortcutKeys|ModifierKeys|Keyboard\.Modifiers|AccessKey|HandleShortcut",
    "media_session": r"MediaSession|mediaSession|MediaPlayPause|MediaNextTrack|MediaPreviousTrack|MediaStop|SystemMediaTransportControls"
}
SOURCE = ("*.cs","*.xaml","*.js","*.mjs","*.cjs","*.ts","*.tsx","*.jsx","*.html",
          "*.cpp","*.c","*.h","*.hpp","*.rs","*.py","*.ahk","*.ps1","*.json","*.ini",
          "*.xml","*.yaml","*.yml","*.iss","*.reg","*.md")

def git(clone, args, allow_empty=False):
    p = subprocess.run(["git", *args], cwd=clone, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=180, check=False)
    if p.returncode and not (allow_empty and p.returncode == 1):
        raise RuntimeError("git " + args[0] + " failed with exit " + str(p.returncode))
    return p.stdout

def scan(clone, revision):
    if not re.fullmatch(r"[a-fA-F0-9]{40}|[a-fA-F0-9]{64}", revision):
        raise ValueError("use exact commit SHA, not a moving branch name")
    resolved = git(clone, ["rev-parse","--verify",revision+"^{commit}"]).decode().strip()
    if resolved.lower() != revision.lower():
        raise ValueError("revision is not the pinned commit")
    rows = []
    for category, pattern in PATTERNS.items():
        raw = git(clone, ["grep","--no-color","--full-name","-n","-z","-I","-i","-E",
                          "-e",pattern,revision,"--",*SOURCE], allow_empty=True)
        # git grep -z -n emits tree:path NUL line-number NUL matching text LF.
        # Fail closed on unexpected output; never silently drop a candidate.
        cursor = 0
        while cursor < len(raw):
            p1 = raw.find(b"\0", cursor)
            p2 = raw.find(b"\0", p1 + 1) if p1 >= 0 else -1
            end = raw.find(b"\n", p2 + 1) if p2 >= 0 else -1
            if min(p1,p2,end) < 0:
                raise ValueError("unexpected git grep record")
            name = raw[cursor:p1].decode("utf-8", errors="surrogateescape")
            line = int(raw[p1+1:p2])
            if not name.startswith(revision+":"):
                raise ValueError("unexpected tree identity")
            # Deliberately do not export matched source text.
            rows.append({"path":name[len(revision)+1:],"line":line,"category":category})
            cursor = end + 1
    rows.sort(key=lambda x:(x["path"],x["line"],x["category"]))
    return {"schema":1,"utc":datetime.now(timezone.utc).isoformat(),"revision":resolved,
            "categories":list(PATTERNS),"candidateCount":len(rows),"candidates":rows,
            "completeShortcutAudit":False,"runtimeVerified":False,
            "note":"Review each candidate, registration ownership, foreground/tray lifetime, config and external/native/binary inputs. Absence of lexical matches is not proof."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--clone",type=Path,required=True)
    parser.add_argument("--revision",required=True)
    parser.add_argument("--output",type=Path,required=True)
    a = parser.parse_args()
    if a.output.exists() or a.output.is_symlink():
        raise ValueError("new receipt path required")
    result = scan(a.clone.resolve(),a.revision)
    with a.output.open("x",encoding="utf-8") as f:
        json.dump(result,f,ensure_ascii=True,indent=2)
        f.write("\n")
    # Inventory always requires semantic review; not a certification gate.
    return 0

if __name__ == "__main__":
    sys.exit(main())
