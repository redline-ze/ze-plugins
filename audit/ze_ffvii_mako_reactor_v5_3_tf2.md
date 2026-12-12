# ze_ffvii_mako_reactor_v5_3_tf2 — static audit

Status: **FAIL** · BLOCKER 1 · MAJOR 3 · MINOR 12

Source: `tf/maps/ze_ffvii_mako_reactor_v5_3_tf2.bsp` on the VPS (165 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| BLOCKER | FastDL .bz2 is stale (does not unpack to the live BSP) | maps/ze_ffvii_mako_reactor_v5_3_tf2.bsp.bz2 unpacks to 164548544 bytes vs live BSP 164548396 bytes / different MD5 | [STATIC-VERIFIED] | Re-create the .bz2 from the live BSP; new clients get 'map differs from server' otherwise. |

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_ffvii_mako_reactor_v5_3_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_ffvii_mako_reactor_v5_3.bsp` (97 MB).

## B. Profile ↔ BSP

No findings.

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- boss counter `bahamut_fulgor`: min 0, max 50, start 0; 2 modifier output(s): logic_timer 'bahamut_1' hammerid 2707 OnTimer -> Add(1); logic_relay 'congelar_baha' hammerid 3381 OnTrigger -> Subtract(5)
- boss counter `bahamut_fulgor_ex`: min 0, max 85, start 0; 1 modifier output(s): logic_timer 'bahamut_1' hammerid 2707 OnTimer -> Add(1)
- boss counter `bahamut_vida`: min 0, max 20000, start 250; 8 modifier output(s): logic_relay 'bahamut_entry2' hammerid 2890 OnTrigger -> Subtract(1750); prop_dynamic 'bahamut' hammerid 3021 OnHealthChanged -> Subtract(1) [prop_dynamic health 0: takes no damage unless the map sets health later]; logic_relay 'danyo' hammerid 3226 OnTrigger -> Subtract(55); logic_relay 'qumar_baha' hammerid 3341 OnTrigger -> Subtract(150); logic_relay 'rayo_baha' hammerid 3382 OnTrigger -> Subtract(85); logic_relay 'bah_cast_cura' hammerid 3593 OnTrigger -> Add(150) (+2 more)
- 24 func_button/func_rot_button (9 unnamed), 1 start locked, 3 single-use (wait -1); ignore_buttons lists 8. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin: 1 server say message(s) match the stage-clear regex, e.g. `say ** MAP COMPLETED  ** ZM ROUNDS **`.
- CS:S original had 8 named weapon_* item(s); profile has 8 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | CS:S/ZR server commands left in the map (unknown in TF2, no effect) | 4 statement(s): mp_freezetime 0, zombie_delete_dropped_weapons 0.0, zombie_timer_max 6, zombie_timer_min 5 | [STATIC-VERIFIED] | The current porter drops these (SERVERCMD_INERT_PREFIXES); harmless console noise until re-ported. |

Checked:

- 1x env_hudhint.
- 3x game_score.
- 1x point_clientcommand.
- Spawns: 32 BLU (humans), 32 RED (zombies), 0 any-team.
- CS:S original: 32 CT, 32 T spawns.
- 3 filter_activator_tfteam (TeamNum {'2': 2, '3': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x118, mp_freezetime x1, mp_roundtime x1, zombie_delete_dropped_weapons x1, sv_turbophysics x1, zombie_timer_min x1, zombie_timer_max x1 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Model material missing (purple/black model) | 1 file(s) in materials/models/ffvii/casa: doubledoors001a.vmt; referenced by models/ffvii/casa.mdl (1 $cdmaterials dirs tried) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the model's VMT/VTF |
| MAJOR | Missing texture ($basetexture) | 3 file(s) in materials/decals: decalmetalgrate007a.vtf, prodpipestain01.vtf, wires02.vtf; referenced by materials/decals/decalmetalgrate007a.vmt [$basetexture] (+2 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/metal: metalrail011a.vtf; referenced by materials/effects/metalrail011a.vmt [$basetexture] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Missing material (purple/black checker) (broken-glass overlay) | 1 file(s) in materials/glass: offwndwb_break.vmt; referenced by materials/glass/prodwndwa.vmt [$crackmaterial] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VMT and its VTFs from the CS:S VPK |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/effects: vol_light64x256.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 2 file(s) in models/props_canal: refinery_02_skybox.phy, refinery_05_skybox.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Particle effect not found in any .pcf | 4 file(s) in /: building_explosion, strider_brain_geyser_01, strider_cannon_impact, striderbuster_explode_core; referenced by info_particle_system#579 'monstruo_particulas3' (+3 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the .pcf and a maps/<map>_particles.txt manifest |
| MINOR | Missing texture ($dudvmap) | 1 file(s) in materials/stone: stonefloor003a_dudv.vtf; referenced by materials/lotr/glassbrick.vmt [$dudvmap] (model models/ffvii_hielo.mdl) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VTF |
| MINOR | Missing texture ($envmapmask) | 1 file(s) in materials/wood: woodwall009a_spec.vtf; referenced by materials/wood/woodwall009a.vmt [$envmapmask] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Packed world materials without $surfaceprop | 56 VMT(s), e.g. materials/rafuron/fvii/train_gutterandpipes_fix.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Packed particle manifest has the pre-port map name | maps/ze_ffvii_mako_reactor_v5_3_particles.txt (engine loads maps/ze_ffvii_mako_reactor_v5_3_tf2_particles.txt) | [STATIC-VERIFIED] | Porter: rename on pack. |

Checked:

- Lighting: LDR 18715132 B, HDR 0 B, 0 cubemaps, 170 overlays; checked 330 materials, 214 models, 851 static props, 112 sound refs, 86 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

No findings.

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: materials/metal/metalladder001a.vmt; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 28 trigger_push (max speed 400000); 7 at ≥1000 u/s.
- 33 trigger_hurt; 18 deal ≥10000.
- 36 doors/movers/trains (max speed 1200).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Outputs target entities missing in the CS:S original too | 23 target(s): 'aaa' ← trigger_multiple 'text' hammerid 2916 OnStartTouch.ShowHudHint; 'bahamut_end2' ← logic_relay 'trigger_extreme2_ex' hammerid 3639 OnTrigger.ForceSpawn; 'boomfix' ← logic_relay 'boom' hammerid 2210 OnTrigger.Enable; 'calcvidaf' ← trigger_once hammerid 1996 OnStartTouch.Disable (+1 more); 'doubledamage' ← logic_compare 'bahamut_3' hammerid 2708 OnEqualTo.Enable (+1 more); 'escena_final' ← logic_relay 'lag_fix' hammerid 3314 OnTrigger.ForceSpawn; 'facil_breakable3' ← trigger_once 'comienza_huida' hammerid 1994 OnStartTouch.Break; 'final_timer' ← trigger_once 'puertafinal' ham … (full list in results.csv) | [STATIC-VERIFIED] | Pre-existing map bugs, same behaviour as CS:S; ignore unless a stage breaks. |

Checked:

- Entity lump: 1411 entities, ≈1254 networked (edict-using, heuristic); plugin adds ≈16 button + 28 breakable glow sprites + 8 item orbs; +448 for 64 players ⇒ ≈1754 of 2048 edicts. BSP 165 MB, pakfile 1592 files / 134 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | CS:S round time command not translated | trigger_once hammerid 824509 OnStartTouch -> 'mp_roundtime 9' (minutes, CS:S); TF2 ignores it, so sm_rlze_default_roundtime 900 s applies | [STATIC-VERIFIED] | The current porter rewrites it to roundtime_new 540; re-port or entity-patch. |

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 7 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161); 1 stage-clear say message(s) → stage auto-win
- Setup time: sm_rlze_setup_time = 30.

## H. Plugin-side

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | 'Use Opens' doors rely on +use | 2 func_door/func_door_rotating with spawnflag 256, e.g. func_door 'puertas_1' hammerid 2136, func_door 'puertas_2' hammerid 2152 | [NEEDS-INGAME] | Only +use opens them (mapbridge forces tf_allow_player_use 1, addons/sourcemod/scripting/rlze_mapbridge.sp:536); confirm E opens them. |

Checked:

- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
