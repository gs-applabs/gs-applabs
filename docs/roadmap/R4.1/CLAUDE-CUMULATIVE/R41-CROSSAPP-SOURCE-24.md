# PASS 17 — Cinematic Engine R187–R189 source handoff

Commits 0016348f826ccd72cc7866ddaeb8806aeb7e4868, 1d16691e4f3c05b74251c14bd0ac14b96ec669e9, branch chatgpt/cinematic-code-first-r135. Previous exact head 5c633eb595c6fa857b1427c0c6a8a046209ce425. No force or release.

- gltf_graph.py: explicit allowlist, required enclosing object validation, additional nine material properties and thirty texture-transform paths.
- gltf_pbr.py: per-frame immutable material overrides, combined emissive factor/strength, RGB/alpha UV synchronization; conservative range limits. Verify malformed ancestors, missing extension declarations, invalid bounds, cubic overshoot, simultaneous emissive channels, static cache identity, animated texture rotation/scale/offset and tangent/mipmap behavior.
- vulkan_immutable_cache.py: completed-frame LRU for logical headroom instead of unconditional whole-cache reset, preserves recent resources/history. Verify cleanup exceptions, entry cap, zero budget, headroom shrink, repeated pressure, session failure and actual Vulkan resource lifetime. Existing tests may need updates for selective eviction behavior.
- Source-only: no builds/tests/CI/renders, GPU certification or physical VRAM measurement. No full conformance, no new criterion credit. Historical 55/75 unchanged.
- Divergent main and feat/cinematic-claude-r134 not merged; complete exact-diff reconciliation still open. Camera/light, scalar component and integer pointers, other glTF extensions, native shader parity, production models/assets and installer remain open.

Next: PASS 18 physics and coupling; PASS 19 actual production recipes, models and assets.
