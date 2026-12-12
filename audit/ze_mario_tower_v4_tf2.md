# ze_mario_tower_v4_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 1 · MINOR 3

Source: `tf/maps/ze_mario_tower_v4_tf2.bsp` on the VPS (38 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_mario_tower_v4_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_mario_tower_v4.bsp` (39 MB).
- FastDL `maps/ze_mario_tower_v4_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

No findings.

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- 0 func_button/func_rot_button (0 unnamed), 0 start locked, 0 single-use (wait -1); ignore_buttons lists 0. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 0 named weapon_* item(s); profile has 0 item(s).

## C. CS:S leftovers, teams, commands

No findings.

Checked:

- Spawns: 28 BLU (humans), 28 RED (zombies), 0 any-team.
- CS:S original: 28 CT, 28 T spawns.
- 2 filter_activator_tfteam (TeamNum {'3': 1, '2': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x16 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Packed world materials without $surfaceprop | 21 VMT(s), e.g. materials/water/water_lava01_dx70.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |

Checked:

- Lighting: LDR 6439980 B, HDR 0 B, 0 cubemaps, 0 overlays; checked 62 materials, 7 models, 0 static props, 6 sound refs, 0 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 61 trigger_hurt deal 500–3000/s (e.g. trigger_hurt 'sunburn'); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 4 trigger_push (max speed 1400); 1 at ≥1000 u/s.
- 61 trigger_hurt; 0 deal ≥10000.
- 11 doors/movers/trains (max speed 1300).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

No findings.

Checked:

- Entity lump: 445 entities, ≈439 networked (edict-using, heuristic); plugin adds ≈0 button + 49 breakable glow sprites + 0 item orbs; +448 for 64 players ⇒ ≈936 of 2048 edicts. BSP 38 MB, pakfile 309 files / 29 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | No static human win path found | no BLU game_round_win output, no start-disabled nuke trigger_hurt, no stage-clear say message | [NEEDS-INGAME] | Rounds may only end on the timer (zombie win); playtest the final stage and add a win output if needed. |
| MINOR | Fewer BLU spawns than a full server | 28 BLU/any spawns (CS:S original had 28 CT); every player starts BLU (addons/sourcemod/scripting/rlze_core.sp:492-500); tf_avoidteammates 1 (addons/sourcemod/scripting/rlze_core.sp:281) lets teammates overlap | [NEEDS-INGAME] | Check a full server spawns without anyone stuck in world geometry. |

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: none found
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

No findings.

Checked:

- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
