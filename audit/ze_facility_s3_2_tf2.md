# ze_facility_s3_2_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 6 · MINOR 9

Source: `tf/maps/ze_facility_s3_2_tf2.bsp` on the VPS (94 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_facility_s3_2_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_facility_s3_2.bsp` (41 MB).
- FastDL `maps/ze_facility_s3_2_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

No findings.

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- boss counter `stage2_boss_hp`: min 0, max 999999, start 200; 2 modifier output(s): trigger_multiple 'stage2_boss_hptrigger' hammerid 269464 OnStartTouch -> Add(75); func_physbox 'stage2_boss_physbox' hammerid 313030 OnHealthChanged -> Subtract(1) [debris collision (made shootable by sm_rlze_shootable_debris)]
- boss breakable `stage2_boss_physbox`: func_physbox, health 100000000000000, spawnflags 57344, material 1, debris→shootable
- 33 func_button/func_rot_button (0 unnamed), 3 start locked, 3 single-use (wait -1); ignore_buttons lists 11. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 5 named weapon_* item(s); profile has 5 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | point_servercommand runs a non-allowlisted command: exec | 1 output(s), e.g. logic_auto hammerid 84757 OnMapSpawn -> 'exec facility/master'; statements: 'exec facility/master'. cfg/facility/master.cfg (packed) sets 44 cvars/commands; outside allowlist and not ZR-inert: mp_flashlight, mp_roundtime, sv_specspeed | [NEEDS-INGAME] | A map-driven exec runs whatever the cfg holds with server rights; blank the Command in an entity patch (TF2 needs none of these CS:S/ZR settings). |
| MINOR | CS:S/ZR server commands left in the map (unknown in TF2, no effect) | 2 statement(s): zr_class_modify humans no_fall_damage 0, zr_class_reload @all | [STATIC-VERIFIED] | The current porter drops these (SERVERCMD_INERT_PREFIXES); harmless console noise until re-ported. |

Checked:

- 1x game_score.
- Spawns: 32 BLU (humans), 32 RED (zombies), 0 any-team.
- CS:S original: 32 CT, 32 T spawns.
- 2 filter_activator_tfteam (TeamNum {'2': 1, '3': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x49, exec x1, zr_class_modify x1, zr_class_reload x1 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Missing material (purple/black checker) | 3 file(s) in materials/metal: metalpipe001b.vmt, metalwall037a.vmt, metalwall046a.vmt; referenced by world surface (texdata) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VMT and its VTFs |
| MAJOR | Model material missing (purple/black model) | 4 file(s) in materials/models/props/tacticalwolf_models/facility/drill: metalcombinegrate001a.vmt, metalhull013a.vmt, metaltruss017a.vmt, prodcaution.vmt; referenced by models/props/tacticalwolf_models/facility/drill.mdl (1 $cdmaterials dirs tried) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the model's VMT/VTF |
| MAJOR | Model material missing (purple/black model) | 3 file(s) in materials/models/props/tacticalwolf_models/facility/helicopter: metalcomputerpanel001a.vmt, metalstainless01.vmt, metalwall074a.vmt; referenced by models/props/tacticalwolf_models/facility/helicopter.mdl (1 $cdmaterials dirs tried) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the model's VMT/VTF |
| MAJOR | Missing texture ($basetexture) | 3 file(s) in materials/decals: decalmetalgrate025a.vtf, decalmetalmanhole004a.vtf, {target.vtf; referenced by materials/decals/decalmetalgrate025a.vmt [$basetexture] (+2 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/metal: metaltruss022b.vtf; referenced by materials/effects/metaltruss022b.vmt [$basetexture] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/models/props_industrial: warehouse_shelves.vtf; referenced by materials/models/props_industrial/warehouse_shelves.vmt [$basetexture] (model models/props_industrial/warehouse_shelf001.mdl) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props_lab: eyescanner.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Packed world materials without $surfaceprop | 18 VMT(s), e.g. materials/metal/metalgrate004a.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Packed particle manifest has the pre-port map name | maps/ze_facility_s3_2_particles.txt (engine loads maps/ze_facility_s3_2_tf2_particles.txt) | [STATIC-VERIFIED] | Porter: rename on pack. |

Checked:

- Lighting: LDR 17045424 B, HDR 0 B, 0 cubemaps, 47 overlays; checked 188 materials, 118 models, 1144 static props, 81 sound refs, 9 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 2 trigger_hurt deal 155–8000/s (e.g. trigger_hurt 'item_prototype_hurt' hammerid 273867); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: materials/metal/metalladder001a.vmt; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 11 trigger_push (max speed 4000); 3 at ≥1000 u/s.
- 10 trigger_hurt; 2 deal ≥10000.
- 38 doors/movers/trains (max speed 100).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Outputs target CS:S-only entities the porter stripped | 1 target(s): 'item_ammo_equip' ← trigger_multiple 'item_ammo_trigger' hammerid 241029 OnStartTouch.Use (was game_player_equip) | [STATIC-VERIFIED] | Dead outputs, no effect in TF2 (e.g. weapon equips); porter could drop them too. |
| MINOR | Outputs target entities missing in the CS:S original too | 2 target(s): 'kill_all_trig' ← func_button 'kill_all' hammerid 172697 OnPressed.Enable (+1 more); 'stage1_afktele1' ← func_door 'stage1_2_door04' hammerid 88760 OnFullyOpen.Enable | [STATIC-VERIFIED] | Pre-existing map bugs, same behaviour as CS:S; ignore unless a stage breaks. |

Checked:

- Entity lump: 1070 entities, ≈1010 networked (edict-using, heuristic); plugin adds ≈22 button + 8 breakable glow sprites + 5 item orbs; +448 for 64 players ⇒ ≈1493 of 2048 edicts. BSP 94 MB, pakfile 846 files / 72 MB.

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
| MINOR | 'Use Opens' doors rely on +use | 4 func_door/func_door_rotating with spawnflag 256, e.g. func_door 'stage1_2_door03' hammerid 79509, func_door 'stage1_2_door04' hammerid 88760, func_door_rotating 'stage1_1_door02' hammerid 72422, func_door_rotating 'stage1_1_door02' hammerid 72426 | [NEEDS-INGAME] | Only +use opens them (mapbridge forces tf_allow_player_use 1, addons/sourcemod/scripting/rlze_mapbridge.sp:536); confirm E opens them. |

Checked:

- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
