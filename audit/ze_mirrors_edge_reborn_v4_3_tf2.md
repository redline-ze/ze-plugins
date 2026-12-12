# ze_mirrors_edge_reborn_v4_3_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 2 · MINOR 7

Source: `tf/maps/ze_mirrors_edge_reborn_v4_3_tf2.bsp` on the VPS (31 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_mirrors_edge_reborn_v4_3_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_mirrors_edge_reborn_v4_3.bsp` (28 MB).
- FastDL `maps/ze_mirrors_edge_reborn_v4_3_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Templated items not present when rlze_items looks for them | 1 item(s): the point_template removes the carrier at map spawn (spawnflag 1 not set) and no logic_auto re-spawns it with preserved names (spawnflag 2) before the round-start resolve: unammo_weapon (point_template 'unammo_template' hammerid 22343 sf 2; no ForceSpawn found) | [STATIC-VERIFIED] | rlze_items resolves carriers by exact name once, 1 s after round start (addons/sourcemod/scripting/rlze_items.sp:808, 236-243); copies spawned later (or renamed &0001 without sf 2) are never tracked. Needs template support (see H). |

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- 12 func_button/func_rot_button (7 unnamed), 0 start locked, 6 single-use (wait -1); ignore_buttons lists 2. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 1 named weapon_* item(s); profile has 1 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | point_servercommand runs a non-allowlisted command: exec | 1 output(s), e.g. logic_auto hammerid 837 OnMapSpawn -> 'exec mirrorsconfig.cfg'; statements: 'exec mirrorsconfig.cfg'. cfg/mirrorsconfig.cfg (packed) sets 22 cvars/commands; outside allowlist and not ZR-inert: mp_flashlight, mp_roundtime | [NEEDS-INGAME] | A map-driven exec runs whatever the cfg holds with server rights; blank the Command in an entity patch (TF2 needs none of these CS:S/ZR settings). |
| MINOR | point_servercommand runs a non-allowlisted command: mp_flashlight | 1 output(s), e.g. logic_relay 'zm_comandos' hammerid 11296 OnTrigger -> 'mp_flashlight 0'; statements: 'mp_flashlight 0' | [STATIC-VERIFIED] | mapbridge forces mp_flashlight 1 (addons/sourcemod/scripting/rlze_mapbridge.sp:537); a map setting it to 0 turns flashlights off mid-round. Drop it in an entity patch. |
| MINOR | CS:S/ZR server commands left in the map (unknown in TF2, no effect) | 14 statement(s): zr_infect_mzombie_ratio 10, zr_infect_mzombie_respawn 1, zr_infect_spawntime_max 14, zr_infect_spawntime_min 14, zr_respawn 1, zr_respawn_delay 1, zr_restrict awp, zr_restrict g3sg1 | [STATIC-VERIFIED] | The current porter drops these (SERVERCMD_INERT_PREFIXES); harmless console noise until re-ported. |

Checked:

- 1x env_hudhint.
- 2x game_score.
- Spawns: 64 BLU (humans), 64 RED (zombies), 0 any-team.
- CS:S original: 64 CT, 64 T spawns.
- 2 filter_activator_tfteam (TeamNum {'3': 1, '2': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x105, zr_restrict x5, zr_infect_mzombie_respawn x2, exec x1, sv_turbophysics x1, mp_flashlight x1, mp_roundtime x1, sv_airaccelerate x1, zr_respawn x1, zr_respawn_delay x1, zr_ztele_zombie x1, zr_infect_mzombie_ratio x1, zr_zspawn x1, zr_infect_spawntime_max x1, zr_infect_spawntime_min x1 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Missing sound file (silent) | 1 file(s) in /: soundscript:Bot.StuckSound; referenced by func_door#26 'doorlift' hammerid 366 [noise1] (+1 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack it or add it to FastDL |
| MINOR | Packed world materials without $surfaceprop | 26 VMT(s), e.g. materials/trolltextures/normal mode.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |

Checked:

- Lighting: LDR 1157692 B, HDR 0 B, 0 cubemaps, 0 overlays; checked 55 materials, 10 models, 78 static props, 28 sound refs, 0 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

No findings.

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 18 trigger_push (max speed 1200); 2 at ≥1000 u/s.
- 3 trigger_hurt; 3 deal ≥10000.
- 21 doors/movers/trains (max speed 128).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Outputs target CS:S-only entities the porter stripped | 1 target(s): 'dar_balas' ← trigger_multiple 'unlimitedammo_trigger' hammerid 22327 OnStartTouch.Use (was game_player_equip) | [STATIC-VERIFIED] | Dead outputs, no effect in TF2 (e.g. weapon equips); porter could drop them too. |

Checked:

- Entity lump: 422 entities, ≈393 networked (edict-using, heuristic); plugin adds ≈10 button + 12 breakable glow sprites + 1 item orbs; +448 for 64 players ⇒ ≈864 of 2048 edicts. BSP 31 MB, pakfile 148 files / 25 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | CS:S round time command not translated | logic_relay 'zm_comandos' hammerid 11296 OnTrigger -> 'mp_roundtime 9' (minutes, CS:S); TF2 ignores it, so sm_rlze_default_roundtime 900 s applies | [STATIC-VERIFIED] | The current porter rewrites it to roundtime_new 540; re-port or entity-patch. |

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 3 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | momentary_rot_button is not handled by hit-to-press | momentary_rot_button 'manivela_1' hammerid 42647; mapbridge only scans func_button/func_rot_button (addons/sourcemod/scripting/rlze_mapbridge.sp:1107-1110, 1550-1551) | [NEEDS-INGAME] | Players can only turn it with +use (tf_allow_player_use 1); playtest, or add momentary_rot_button support. |

Checked:

- Proposal: template-aware items in rlze_items (hook point_template OnEntitySpawned and resolve the carrier by name prefix) — 1 item(s) here depend on it.
- Proposal: profile key `extra_button_classes` (e.g. "momentary_rot_button") so mapbridge can glow/aim-press 1 momentary button(s).
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
