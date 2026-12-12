# zm_atix_helicopter_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 1 · MINOR 6

Source: `tf/maps/zm_atix_helicopter_tf2.bsp` on the VPS (73 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/zm_atix_helicopter_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `zm_atix_helicopter.bsp` (16 MB).
- FastDL `maps/zm_atix_helicopter_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

No findings.

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- 26 func_button/func_rot_button (23 unnamed), 0 start locked, 0 single-use (wait -1); ignore_buttons lists 0. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 0 named weapon_* item(s); profile has 0 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

No findings.

Checked:

- 1x env_hudhint.
- 2x game_score.
- Spawns: 43 BLU (humans), 27 RED (zombies), 0 any-team.
- CS:S original: 43 CT, 27 T spawns.

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/models/props_industrial: warehouse_shelves.vtf; referenced by materials/models/props_industrial/warehouse_shelves.vmt [$basetexture] (model models/props_industrial/warehouse_shelf001.mdl) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Missing texture ($detail) | 1 file(s) in materials/detail: dt_metal1.vtf; referenced by materials/cs_havana/{fence3.vmt [$detail] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Missing texture ($envmap) | 1 file(s) in materials/environment maps: cs_office.vtf; referenced by materials/decals/offinspa.vmt [$envmap] (+2 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Packed world materials without $surfaceprop | 24 VMT(s), e.g. materials/decals/italy_poster4.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |

Checked:

- Lighting: LDR 2955380 B, HDR 0 B, 0 cubemaps, 82 overlays; checked 236 materials, 56 models, 61 static props, 32 sound refs, 0 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 7 trigger_hurt deal 8000–8000/s (e.g. trigger_hurt 'nuke_hurt'); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: materials/halflife/{ladder2.vmt; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 7 trigger_push (max speed 700); 0 at ≥1000 u/s.
- 7 trigger_hurt; 0 deal ≥10000.
- 15 doors/movers/trains (max speed 250).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Outputs target entities missing in the CS:S original too | 1 target(s): 'walls_trigger_hurt' ← trigger_once OnTrigger.Enable | [STATIC-VERIFIED] | Pre-existing map bugs, same behaviour as CS:S; ignore unless a stage breaks. |

Checked:

- Entity lump: 580 entities, ≈560 networked (edict-using, heuristic); plugin adds ≈26 button + 60 breakable glow sprites + 0 item orbs; +448 for 64 players ⇒ ≈1094 of 2048 edicts. BSP 73 MB, pakfile 501 files / 67 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

No findings.

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 5 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161); ZM mode: survivors win when the round timer runs out (addons/sourcemod/scripting/rlze_core.sp:1722)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | 'Use Opens' doors rely on +use | 6 func_door/func_door_rotating with spawnflag 256, e.g. func_door_rotating 'fridge_door2', func_door_rotating 'fridge_door1', func_door_rotating, func_door_rotating | [NEEDS-INGAME] | Only +use opens them (mapbridge forces tf_allow_player_use 1, addons/sourcemod/scripting/rlze_mapbridge.sp:536); confirm E opens them. |

Checked:

- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
