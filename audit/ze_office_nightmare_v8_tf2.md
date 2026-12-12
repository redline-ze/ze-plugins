# ze_office_nightmare_v8_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 2 · MINOR 11

Source: `tf/maps/ze_office_nightmare_v8_tf2.bsp` on the VPS (83 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_office_nightmare_v8_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_office_nightmare_v8.bsp` (22 MB).
- FastDL `maps/ze_office_nightmare_v8_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

No findings.

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- 13 func_button/func_rot_button (0 unnamed), 0 start locked, 10 single-use (wait -1); ignore_buttons lists 2. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 3 named weapon_* item(s); profile has 3 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Map message sent to the console without 'say' (never shown) | trigger_once 'lasttriggeronce' OnStartTouch -> '*** Call help from radio at other side of pound***' | [STATIC-VERIFIED] | Prefix with 'say ' in an entity patch if players should see it. |

Checked:

- Spawns: 33 BLU (humans), 31 RED (zombies), 0 any-team.
- CS:S original: 33 CT, 31 T spawns.
- 1 filter_activator_tfteam (TeamNum {'2': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x16, *** x1 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/decals: decalstreet005a.vtf; referenced by materials/decals/decalstreet005a.vmt [$basetexture] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/models/props_industrial: warehouse_shelves.vtf; referenced by materials/models/props_industrial/warehouse_shelves.vmt [$basetexture] (model models/props_industrial/warehouse_shelf001.mdl) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Collision model (.phy) missing | 2 file(s) in models/props/cs_italy: it_logs.phy, winerack_large.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 2 file(s) in models/props/de_inferno: bushgreenbig.phy, tree_group.phy; referenced by prop_dynamic#321, prop_dynamic#322, prop_dynamic#323 (+1 more) (+1 more) — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/de_train: de_train_securityguard.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Missing texture ($detail) | 1 file(s) in materials/detail: dt_metal1.vtf; referenced by materials/cs_havana/{fence3.vmt [$detail] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Missing texture ($envmap) | 1 file(s) in materials/environment maps: cs_office.vtf; referenced by materials/decals/offpaintinge.vmt [$envmap] (+2 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Missing texture ($iris) | 2 file(s) in materials/models/hostages: pupil_l.vtf, pupil_r.vtf; referenced by materials/models/hostages/eyeball_l.vmt [$iris] (model models/props/de_train/de_train_securityguard.mdl) (+1 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Packed world materials without $surfaceprop | 23 VMT(s), e.g. materials/decals/decalstreet005a.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Cubemaps are packed under the pre-port map name | pak has materials/maps/ze_office_nightmare_v8; the engine looks up default cubemaps under materials/maps/ze_office_nightmare_v8_tf2/ | [NEEDS-INGAME] | Brushes keep their patched cubemaps; props/models fall back to the default cubemap. Porter: re-path or rebuild cubemaps (buildcubemaps). |

Checked:

- Lighting: LDR 2844880 B, HDR 0 B, 1 cubemaps, 0 overlays; checked 145 materials, 60 models, 145 static props, 35 sound refs, 0 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 1 trigger_hurt deal 1000–1000/s (e.g. trigger_hurt 'traphurter'); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 5 trigger_hurt; 0 deal ≥10000.
- 16 doors/movers/trains (max speed 512).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

No findings.

Checked:

- Entity lump: 410 entities, ≈404 networked (edict-using, heuristic); plugin adds ≈11 button + 22 breakable glow sprites + 3 item orbs; +448 for 64 players ⇒ ≈888 of 2048 edicts. BSP 83 MB, pakfile 657 files / 75 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

No findings.

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 3 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | 'Use Opens' doors rely on +use | 2 func_door/func_door_rotating with spawnflag 256, e.g. func_door_rotating 'rotatedoor1', func_door_rotating 'rotatedoor1' | [NEEDS-INGAME] | Only +use opens them (mapbridge forces tf_allow_player_use 1, addons/sourcemod/scripting/rlze_mapbridge.sp:536); confirm E opens them. |

Checked:

- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
