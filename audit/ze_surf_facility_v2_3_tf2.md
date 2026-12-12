# ze_surf_facility_v2_3_tf2 — static audit

Status: **PASS** · BLOCKER 0 · MAJOR 0 · MINOR 2

Source: `tf/maps/ze_surf_facility_v2_3_tf2.bsp` on the VPS (36 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_surf_facility_v2_3_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_surf_facility_v2_3.bsp` (17 MB).
- FastDL `maps/ze_surf_facility_v2_3_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

No findings.

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- 0 func_button/func_rot_button (0 unnamed), 0 start locked, 0 single-use (wait -1); ignore_buttons lists 0. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 7 named weapon_* item(s); profile has 7 item(s).

## C. CS:S leftovers, teams, commands

No findings.

Checked:

- Spawns: 37 BLU (humans), 37 RED (zombies), 0 any-team.
- CS:S original: 37 CT, 37 T spawns.
- 2 filter_activator_tfteam (TeamNum {'2': 1, '3': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x29, sv_accelerate x1, sv_gravity x1, sv_airaccelerate x1, sv_wateraccelerate x1 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Packed world materials without $surfaceprop | 5 VMT(s), e.g. materials/tools/toolsblack.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |

Checked:

- Lighting: LDR 4242808 B, HDR 0 B, 0 cubemaps, 3 overlays; checked 86 materials, 17 models, 404 static props, 4 sound refs, 0 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

No findings.

Checked:

- Player scale 0.7 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈34 wide, 57.4 tall, 43.4 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 35 trigger_push (max speed 1500); 2 at ≥1000 u/s.
- 3 trigger_hurt; 3 deal ≥10000.
- 8 doors/movers/trains (max speed 56).

Unresolved:

- Gaps between 32 and 34 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Duplicate hammerids | 20 ids, e.g. 57 | [STATIC-VERIFIED] | Harmless at runtime; confuses entity patches by hammerid. |

Checked:

- Entity lump: 882 entities, ≈855 networked (edict-using, heuristic); plugin adds ≈0 button + 0 breakable glow sprites + 7 item orbs; +448 for 64 players ⇒ ≈1310 of 2048 edicts. BSP 36 MB, pakfile 261 files / 23 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

No findings.

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 3 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

No findings.

Checked:

- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
