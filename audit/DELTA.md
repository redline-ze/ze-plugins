# Ported-map audit: baseline vs re-ported (2026-12-12)

Baseline: `audit/baseline/` (27 live maps). After: `audit/staged/` (the 23 re-ported maps, audited in staging) plus the 4 unchanged maps from the baseline. Generated with `tools/audit/run_audit.sh`.

| Sev | Finding type | Baseline | After | Delta |
|---|---|---:|---:|---:|
| BLOCKER | FastDL .bz2 is stale (does not unpack to the live BSP) | 2 | 0 | -2 |
| MAJOR | Missing texture ($basetexture) | 25 | 1 | -24 |
| MAJOR | Templated items not present when rlze_items looks for them | 10 | 10 | +0 |
| MAJOR | Model material missing (purple/black model) | 6 | 6 | +0 |
| MAJOR | Missing material (purple/black checker) | 4 | 3 | -1 |
| MAJOR | momentary_rot_button is not handled by hit-to-press | 3 | 3 | +0 |
| MAJOR | Boss counter has no decrement source in the BSP | 1 | 1 | +0 |
| MAJOR | Live BSP has no map profile in the repo | 1 | 1 | +0 |
| MAJOR | No static human win path found | 1 | 1 | +0 |
| MAJOR | Ported item is missing from the profile | 1 | 1 | +0 |
| MAJOR | Templated CS:S item was not ported | 1 | 1 | +0 |
| MAJOR | point_servercommand runs a non-allowlisted command: exec | 1 | 1 | +0 |
| MINOR | Packed particle manifest has the pre-port map name | 12 | 1 | -11 |
| MINOR | Cubemaps are packed under the pre-port map name | 9 | 0 | -9 |
| MINOR | CS:S/ZR server commands left in the map (unknown in TF2, no effect) | 8 | 0 | -8 |
| MINOR | Missing texture ($envmap) | 8 | 2 | -6 |
| MINOR | CS:S round time command not translated | 7 | 0 | -7 |
| MINOR | Missing material (purple/black checker) (broken-glass overlay) | 7 | 0 | -7 |
| MINOR | Missing texture ($detail) | 4 | 0 | -4 |
| MINOR | point_servercommand runs a non-allowlisted command: exec | 4 | 0 | -4 |
| MINOR | point_servercommand runs a non-allowlisted command: mp_flashlight | 3 | 0 | -3 |
| MINOR | Map message sent to the console without 'say' (never shown) | 2 | 0 | -2 |
| MINOR | Missing texture ($bumpmap) | 2 | 1 | -1 |
| MINOR | Missing texture ($envmapmask) | 2 | 1 | -1 |
- Total BLOCKER: 2 -> 0
- Total MAJOR: 54 -> 29
- Total MINOR: 264 -> 201
- Maps with more BLOCKER or MAJOR than their baseline: none
