# ze_metro_world_v1_2_tf2 — static audit

Status: **PASS** · BLOCKER 0 · MAJOR 0 · MINOR 12

Source: `tf/maps/ze_metro_world_v1_2_tf2.bsp` on the VPS (113 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_metro_world_v1_2_tf2.cfg` parses; keys used: ignore_buttons, stage_autowin, convars. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- FastDL `maps/ze_metro_world_v1_2_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

Unresolved:

- No original CS:S BSP found on the VPS for this map (TF2-native or source missing): CS:S diffs in C/E are N/A.

## B. Profile ↔ BSP

No findings.

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- 13 func_button/func_rot_button (11 unnamed), 0 start locked, 13 single-use (wait -1); ignore_buttons lists 2. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin: 2 server say message(s) match the stage-clear regex, e.g. `say *** STAGE 1 BEATEN ***`.

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

No findings.

Checked:

- 2x game_text.
- Spawns: 16 BLU (humans), 16 RED (zombies), 0 any-team.
- 2 filter_activator_tfteam (TeamNum {'2': 1, '3': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x114, roundtime_new x1 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/cs_office: ladder1.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/de_prodigy: prodcables256.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props_gameplay: windowed_door.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 3 file(s) in models/props_island: elevator_panel.phy, gantry_fuse_box.phy, island_jetty_ladder_top.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props_london: london_corkboard_001.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 2 file(s) in models/props_moonbase: moon_gravel_crystal.phy, moon_handrail128.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props_mvm: office_window_strip_02.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 3 file(s) in models/props_trainyard: handrail_thick_128.phy, handrail_thick_256.phy, handrail_thick_64.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Packed world materials without $surfaceprop | 20 VMT(s), e.g. materials/decals/decalgraffiti017a.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |

Checked:

- Lighting: LDR 4286064 B, HDR 4286064 B, 0 cubemaps, 2 overlays; checked 157 materials, 226 models, 706 static props, 11 sound refs, 5 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 1 trigger_hurt deal 2000–2000/s (e.g. trigger_hurt 'metro_gate6_hurt' hammerid 138967); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 1 (none set): TF2 hull 48x82 (duck 62) scaled → ≈48 wide, 82.0 tall, 62.0 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: materials/metal/metalladder001a.vmt; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 4 trigger_push (max speed 7000); 3 at ≥1000 u/s.
- 6 trigger_hurt; 5 deal ≥10000.
- 29 doors/movers/trains (max speed 400).

Unresolved:

- Gaps between 32 and 48 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Outputs target entities that do not exist | 1 target(s): 'stalemate' ← func_button 's1_button' hammerid 232251 OnPressed.RoundWin (+1 more) | [NEEDS-INGAME] | No CS:S original to compare; could be created at runtime (template/AddOutput). |

Checked:

- Entity lump: 562 entities, ≈547 networked (edict-using, heuristic); plugin adds ≈11 button + 3 breakable glow sprites + 0 item orbs; +448 for 64 players ⇒ ≈1009 of 2048 edicts. BSP 113 MB, pakfile 1807 files / 100 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Fewer BLU spawns than a full server | 16 BLU/any spawns; every player starts BLU (addons/sourcemod/scripting/rlze_core.sp:492-500); tf_avoidteammates 1 (addons/sourcemod/scripting/rlze_core.sp:281) lets teammates overlap | [NEEDS-INGAME] | Check a full server spawns without anyone stuck in world geometry. |

Checked:

- Round time: roundtime_new 1800 (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 5 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161); 2 stage-clear say message(s) → stage auto-win
- Setup time: sm_rlze_setup_time = 12.0.

## H. Plugin-side

No findings.

Checked:

- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
