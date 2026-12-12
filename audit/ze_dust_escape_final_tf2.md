# ze_dust_escape_final_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 2 · MINOR 8

Source: `tf/maps/ze_dust_escape_final_tf2.bsp` on the VPS (136 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_dust_escape_final_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_dust_escape_final.bsp` (38 MB).
- FastDL `maps/ze_dust_escape_final_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

No findings.

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- 3 func_button/func_rot_button (3 unnamed), 0 start locked, 3 single-use (wait -1); ignore_buttons lists 0. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 0 named weapon_* item(s); profile has 0 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

No findings.

Checked:

- Spawns: 25 BLU (humans), 25 RED (zombies), 0 any-team.
- CS:S original: 25 CT, 25 T spawns.
- point_servercommand verbs: say x13 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Missing material (purple/black checker) | 2 file(s) in materials: signaturealex.vmt, signaturealex2.vmt; referenced by world surface (texdata) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VMT and its VTFs |
| MAJOR | Missing texture ($basetexture) | 39 file(s) in materials/decals: arrowlf.vtf, arrowrt.vtf, arrowuplf.vtf, arrowuprt.vtf, dict1.vtf, dustflag.vtf, flag01.vtf, holes128_01.vtf, holes128_02.vtf, holes128_03.vtf, holes128_04.vtf, holes128_05.vtf, holes128_06.vtf, holes128_07.vtf, holes128_08.vtf, holes32_02.vtf, holes32_04.vtf, holes32_05.vtf, holes32_06.vtf, holes64_01.vtf, holes64_02.vtf, holes64_03.vtf, holes64_04.vtf, posters03.vtf, posters04.vtf, posters05.vtf, sanddecal01.vtf, sanddecal02.vtf, sanddecal03.vtf, sitea.vtf, siteb.vtf, target.vtf, win_rectang.vtf, win_rectang02.vtf, win_square.vtf, wires01.vtf, wires02.vtf, wir … (full list in results.csv) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Collision model (.phy) missing | 24 file(s) in models/props/de_dust: du_antenna_a.phy, du_antenna_b.phy, du_dome_d2a.phy, du_dome_d2c.phy, du_dome_d2d.phy, du_dome_d2e.phy, du_dome_inside_window.phy, du_dome_star_window.phy, du_door_temple_entrance.phy, du_hanging_rugsa.phy, du_telephone_pole.phy, du_window_2x4_arch.phy, du_window_2x6_arch.phy, du_window_4x4_square.phy, du_window_4x4_square_flat.phy, du_window_4x6_square.phy, du_window_4x8_arch.phy, du_window_4x8_arch_flat.phy, du_window_4x8_square.phy, du_window_4x8_square_flat.phy, du_window_6x8_shutters_flat.phy, du_window_6x8_sill.phy, du_window_bridge.phy, du_window_pala … (full list in results.csv) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Missing sound file (silent) | 1 file(s) in /: soundscript:c4.explode; referenced by ambient_generic#238 'sound' hammerid 4833 [message] (+2 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack it or add it to FastDL |
| MINOR | Missing sound file (silent) | 1 file(s) in sound/ambient/music: hanszimmer.wav; referenced by ambient_generic#189 'snd_radio1' hammerid 1942 [message] — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack it or add it to FastDL |
| MINOR | Soundscapes not defined in TF2 (ambient audio silent) | 5 name(s): dust.indoors, dust.outdoors1, dust.outdoors2, dust2.indoors, dust2.outdoors | [STATIC-VERIFIED] | Pack scripts/soundscapes_ze_dust_escape_final_tf2.txt with the CS:S definitions (porter). |
| MINOR | Packed world materials without $surfaceprop | 55 VMT(s), e.g. materials/decals/win_square.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Cubemaps are packed under the pre-port map name | pak has materials/maps/ze_dust_escape_final; the engine looks up default cubemaps under materials/maps/ze_dust_escape_final_tf2/ | [NEEDS-INGAME] | Brushes keep their patched cubemaps; props/models fall back to the default cubemap. Porter: re-path or rebuild cubemaps (buildcubemaps). |

Checked:

- Lighting: LDR 13414544 B, HDR 0 B, 83 cubemaps, 239 overlays; checked 239 materials, 90 models, 817 static props, 20 sound refs, 0 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

No findings.

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 3 trigger_hurt; 0 deal ≥10000.

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Duplicate hammerids | 1 ids, e.g. 1724 | [STATIC-VERIFIED] | Harmless at runtime; confuses entity patches by hammerid. |

Checked:

- Entity lump: 1088 entities, ≈1070 networked (edict-using, heuristic); plugin adds ≈3 button + 2 breakable glow sprites + 0 item orbs; +448 for 64 players ⇒ ≈1523 of 2048 edicts. BSP 136 MB, pakfile 1037 files / 107 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Fewer BLU spawns than a full server | 25 BLU/any spawns (CS:S original had 25 CT); every player starts BLU (addons/sourcemod/scripting/rlze_core.sp:492-500); tf_avoidteammates 1 (addons/sourcemod/scripting/rlze_core.sp:281) lets teammates overlap | [NEEDS-INGAME] | Check a full server spawns without anyone stuck in world geometry. |

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 3 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

No findings.

Checked:

- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
