# ze_infected_tramway_v3_3_tf2 — static audit

Status: **FAIL** · BLOCKER 1 · MAJOR 1 · MINOR 7

Source: `tf/maps/ze_infected_tramway_v3_3_tf2.bsp` on the VPS (87 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| BLOCKER | FastDL .bz2 is stale (does not unpack to the live BSP) | maps/ze_infected_tramway_v3_3_tf2.bsp.bz2 unpacks to 86560120 bytes vs live BSP 86559460 bytes / different MD5 | [STATIC-VERIFIED] | Re-create the .bz2 from the live BSP; new clients get 'map differs from server' otherwise. |

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_infected_tramway_v3_3_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_infected_tramway_v3_3.bsp` (57 MB).

## B. Profile ↔ BSP

No findings.

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- 11 func_button/func_rot_button (4 unnamed), 2 start locked, 7 single-use (wait -1); ignore_buttons lists 0. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin: 1 server say message(s) match the stage-clear regex, e.g. `say ***Suicide level complete!***`.
- CS:S original had 4 named weapon_* item(s); profile has 4 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

No findings.

Checked:

- 4x game_score.
- Spawns: 33 BLU (humans), 33 RED (zombies), 0 any-team.
- CS:S original: 33 CT, 33 T spawns.
- 2 filter_activator_tfteam (TeamNum {'3': 1, '2': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x53 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/models/props_industrial: warehouse_shelves.vtf; referenced by materials/models/props_industrial/warehouse_shelves.vmt [$basetexture] (model models/props_industrial/warehouse_shelf001.mdl) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Missing material (purple/black checker) (broken-glass overlay) | 1 file(s) in materials/glass: offwndwb_break.vmt; referenced by materials/glass/offwndwb.vmt [$crackmaterial] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VMT and its VTFs from the CS:S VPK |
| MINOR | Missing texture ($envmap) | 1 file(s) in materials/environment maps: cs_office.vtf; referenced by materials/decals/offwhtbrda.vmt [$envmap] (+1 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Packed world materials without $surfaceprop | 18 VMT(s), e.g. materials/vgui/logos/spray_grenaded.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Cubemaps are packed under the pre-port map name | pak has materials/maps/ze_infected_tramway_main, materials/maps/ze_infected_tramway_v3_3; the engine looks up default cubemaps under materials/maps/ze_infected_tramway_v3_3_tf2/ | [NEEDS-INGAME] | Brushes keep their patched cubemaps; props/models fall back to the default cubemap. Porter: re-path or rebuild cubemaps (buildcubemaps). |

Checked:

- Lighting: LDR 5671236 B, HDR 5671236 B, 86 cubemaps, 64 overlays; checked 523 materials, 66 models, 624 static props, 32 sound refs, 0 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 7 trigger_hurt deal 200–5000/s (e.g. trigger_hurt hammerid 5213); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 12 trigger_hurt; 0 deal ≥10000.
- 16 doors/movers/trains (max speed 64).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Outputs target CS:S-only entities the porter stripped | 1 target(s): 'p90_ammo_1' ← trigger_multiple 'banner_h_2_p90_trigger' hammerid 196633 OnStartTouch.use (+3 more) (was game_player_equip) | [STATIC-VERIFIED] | Dead outputs, no effect in TF2 (e.g. weapon equips); porter could drop them too. |
| MINOR | Outputs target entities missing in the CS:S original too | 5 target(s): 'ammobox' ← filter_activator_name 'ammoFilter_2' hammerid 234111 OnPass.Color (+3 more); 'ammoelite_button' ← filter_activator_name 'ammoFilter_2' hammerid 234111 OnPass.Unlock (+1 more); 'ammoelite_particles' ← filter_activator_name 'ammoFilter_2' hammerid 234111 OnPass.Stop (+1 more); 'plans_light' ← logic_relay 'plans_relay' hammerid 131056 Onuser1.LightOff; 'unliammotimer' ← filter_activator_name 'ammoFilter_2' hammerid 234111 OnPass.Disable (+1 more) | [STATIC-VERIFIED] | Pre-existing map bugs, same behaviour as CS:S; ignore unless a stage breaks. |

Checked:

- Entity lump: 913 entities, ≈832 networked (edict-using, heuristic); plugin adds ≈11 button + 47 breakable glow sprites + 4 item orbs; +448 for 64 players ⇒ ≈1342 of 2048 edicts. BSP 87 MB, pakfile 1230 files / 64 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

No findings.

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 4 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161); 1 stage-clear say message(s) → stage auto-win
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

No findings.

Checked:

- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
