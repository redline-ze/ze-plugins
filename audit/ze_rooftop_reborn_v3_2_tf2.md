# ze_rooftop_reborn_v3_2_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 2 · MINOR 9

Source: `tf/maps/ze_rooftop_reborn_v3_2_tf2.bsp` on the VPS (73 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_rooftop_reborn_v3_2_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_rooftop_reborn_v3_2.bsp` (35 MB).
- FastDL `maps/ze_rooftop_reborn_v3_2_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

No findings.

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- 11 func_button/func_rot_button (7 unnamed), 0 start locked, 3 single-use (wait -1); ignore_buttons lists 0. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 0 named weapon_* item(s); profile has 0 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | point_servercommand runs a non-allowlisted command: mp_flashlight | 1 output(s), e.g. logic_relay 'zm_commands' hammerid 31626 OnTrigger -> 'mp_flashlight 0'; statements: 'mp_flashlight 0' | [STATIC-VERIFIED] | mapbridge forces mp_flashlight 1 (addons/sourcemod/scripting/rlze_mapbridge.sp:537); a map setting it to 0 turns flashlights off mid-round. Drop it in an entity patch. |
| MINOR | CS:S/ZR server commands left in the map (unknown in TF2, no effect) | 9 statement(s): zr_infect_mzombie_ratio 6, zr_infect_mzombie_respawn 1, zr_infect_mzombie_respawn 12, zr_infect_spawntime_max 10, zr_infect_spawntime_min 10, zr_respawn 1, zr_respawn_delay 12, zr_zspawn 1 | [STATIC-VERIFIED] | The current porter drops these (SERVERCMD_INERT_PREFIXES); harmless console noise until re-ported. |

Checked:

- Spawns: 32 BLU (humans), 32 RED (zombies), 0 any-team.
- CS:S original: 32 CT, 32 T spawns.
- 2 filter_activator_tfteam (TeamNum {'3': 1, '2': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x80, zr_infect_mzombie_respawn x2, sv_airaccelerate x1, mp_roundtime x1, mp_flashlight x1, zr_infect_spawntime_min x1, zr_infect_spawntime_max x1, zr_zspawn x1, zr_infect_mzombie_ratio x1, zr_ztele_zombie x1, zr_respawn_delay x1, zr_respawn x1 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/models/hostages: glasslens.vtf; referenced by materials/cs_havana/glass2.vmt [$basetexture] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/models/props_industrial: warehouse_shelves.vtf; referenced by materials/models/props_industrial/warehouse_shelves.vmt [$basetexture] (model models/props_industrial/warehouse_shelf001.mdl) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Missing material (purple/black checker) (broken-glass overlay) | 1 file(s) in materials/glass: offwndwb_break.vmt; referenced by materials/glass/offwndwb.vmt [$crackmaterial] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VMT and its VTFs from the CS:S VPK |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/de_tides: tides_chimney.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/de_train: bush2.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Missing texture ($bumpmap) | 1 file(s) in materials/models/props_rooftop: railing01a_normal.vtf; referenced by materials/models/props_rooftop/railing01a.vmt [$bumpmap] (model models/props_rooftop/railing01a.mdl) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Missing texture ($envmap) | 1 file(s) in materials/environment maps: cs_office.vtf; referenced by materials/decals/offpaintingi.vmt [$envmap] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Packed world materials without $surfaceprop | 19 VMT(s), e.g. materials/trolltextures/button sinal.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |

Checked:

- Lighting: LDR 3657496 B, HDR 0 B, 0 cubemaps, 0 overlays; checked 171 materials, 68 models, 131 static props, 14 sound refs, 0 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

No findings.

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: materials/metal/metalladder001a.vmt; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 3 trigger_push (max speed 1000); 1 at ≥1000 u/s.
- 3 trigger_hurt; 3 deal ≥10000.
- 7 doors/movers/trains (max speed 150).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

No findings.

Checked:

- Entity lump: 460 entities, ≈441 networked (edict-using, heuristic); plugin adds ≈11 button + 22 breakable glow sprites + 0 item orbs; +448 for 64 players ⇒ ≈922 of 2048 edicts. BSP 73 MB, pakfile 471 files / 66 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | CS:S round time command not translated | logic_relay 'zm_commands' hammerid 31626 OnTrigger -> 'mp_roundtime 9' (minutes, CS:S); TF2 ignores it, so sm_rlze_default_roundtime 900 s applies | [STATIC-VERIFIED] | The current porter rewrites it to roundtime_new 540; re-port or entity-patch. |

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 3 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

No findings.

Checked:

- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
