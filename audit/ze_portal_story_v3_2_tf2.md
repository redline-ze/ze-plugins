# ze_portal_story_v3_2_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 1 · MINOR 5

Source: `tf/maps/ze_portal_story_v3_2_tf2.bsp` on the VPS (131 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_portal_story_v3_2_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_portal_story_v3_2.bsp` (111 MB).
- FastDL `maps/ze_portal_story_v3_2_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Templated items not present when rlze_items looks for them | 2 item(s): the point_template removes the carrier at map spawn (spawnflag 1 not set) and no logic_auto re-spawns it with preserved names (spawnflag 2) before the round-start resolve: RepulsionGel (point_template 'repulsionGel_temp' hammerid 431369 sf 2; no ForceSpawn found); propulsiongel (point_template 'PropulsionGel_temp' hammerid 431404 sf 2; no ForceSpawn found) | [STATIC-VERIFIED] | rlze_items resolves carriers by exact name once, 1 s after round start (addons/sourcemod/scripting/rlze_items.sp:808, 236-243); copies spawned later (or renamed &0001 without sf 2) are never tracked. Needs template support (see H). |

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- boss counter `glados_hp_1x_counter`: min -1, max 10, start 0; 2 modifier output(s): prop_dynamic 'glados_body' hammerid 56804 OnHealthChanged -> Subtract(1) [prop_dynamic health 0: takes no damage unless the map sets health later]; math_counter 'glados_hp_1x_counter' hammerid 455562 OnHitMin -> SetValue(9)
- boss counter `glados_hp_2x_counter`: min -1, max 10, start 0; 2 modifier output(s): math_counter 'glados_hp_1x_counter' hammerid 455562 OnHitMin -> Subtract(1); math_counter 'glados_hp_2x_counter' hammerid 455583 OnHitMin -> SetValue(9)
- boss counter `glados_hp_3x_counter`: min -1, max 10, start 7; 17 modifier output(s): logic_branch 'lvl1_health_extr' hammerid 103917 OnTrue -> Add(1); logic_branch 'lvl1_health_extr' hammerid 103917 OnTrue -> Add(1); logic_branch 'lvl1_health_extr' hammerid 103917 OnTrue -> Add(1); logic_branch 'lvl1_health_extr' hammerid 103917 OnTrue -> Add(1); logic_branch 'lvl1_health_extr' hammerid 103917 OnTrue -> Add(1); logic_branch 'lvl1_health_hrd' hammerid 151600 OnTrue -> Add(1) (+11 more)
- boss counter `glados_hp_4x_counter`: min -1, max 10, start 2; 4 modifier output(s): math_counter 'glados_hp_3x_counter' hammerid 455585 OnHitMin -> Subtract(1); math_counter 'glados_hp_3x_counter' hammerid 455585 OnHitMax -> Add(1); math_counter 'glados_hp_4x_counter' hammerid 455587 OnHitMin -> SetValue(9); math_counter 'glados_hp_4x_counter' hammerid 455587 OnHitMax -> SetValue(0)
- boss counter `glados_hp_5x_counter`: min -1, max 10, start 0; 2 modifier output(s): math_counter 'glados_hp_4x_counter' hammerid 455587 OnHitMin -> Subtract(1); math_counter 'glados_hp_4x_counter' hammerid 455587 OnHitMax -> Add(1)
- boss counter `lvl1_health_counter`: min 0, max 10000000, start 2800; 5 modifier output(s): logic_branch 'lvl1_health_extr' hammerid 103917 OnTrue -> Add(500); logic_branch 'lvl1_health_hrd' hammerid 151600 OnTrue -> Add(400); logic_branch 'lvl1_health_norm' hammerid 151606 OnTrue -> Add(300); filter_activator_class 'hegrenade_filter' hammerid 211004 OnPass -> Subtract(200); math_counter 'glados_hp_2x_counter' hammerid 455583 OnHitMin -> Subtract(100)
- func_button 'lvl1_portal1_but_blue' hammerid 96086 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button 'lvl1_portal1_but_red' hammerid 96115 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button 'lvl1_portal5_but_blue' hammerid 98606 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button 'lvl1_portal5_but_red' hammerid 98829 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button 'lvl1_portal7_but_blue' hammerid 101105 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button 'lvl1_portal7_but_red' hammerid 101352 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button 'lvl1_portal8_but_blue' hammerid 101723 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button 'lvl1_portal9_but_red' hammerid 101991 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button 'lvl1_portal9_but_blue' hammerid 297962 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button 'lvl1_portal10_but_red' hammerid 297988 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- 16 func_button/func_rot_button (4 unnamed), 10 start locked, 2 single-use (wait -1); ignore_buttons lists 2. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 3 named weapon_* item(s); profile has 3 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

No findings.

Checked:

- 3x game_score.
- Spawns: 32 BLU (humans), 32 RED (zombies), 0 any-team.
- CS:S original: 32 CT, 32 T spawns.
- 2 filter_activator_tfteam (TeamNum {'3': 1, '2': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x100 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Particle effect not found in any .pcf | 3 file(s) in /: bomb_explosion_huge, fire_large_02, fire_large_02_filler; referenced by info_particle_system#321 'lvl1_glados_explosion' (+3 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the .pcf and a maps/<map>_particles.txt manifest |
| MINOR | Missing texture ($phongexponenttexture) | 1 file(s) in materials/models/props: box_dropper_tube_exponent.vtf; referenced by materials/models/props/box_dropper_tube.vmt [$phongexponenttexture] (model models/props/box_dropper.mdl) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VTF |
| MINOR | Packed world materials without $surfaceprop | 16 VMT(s), e.g. materials/de_train/train_cautionstripe.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Packed particle manifest has the pre-port map name | maps/ze_portal_story_v3_2_particles.txt (engine loads maps/ze_portal_story_v3_2_tf2_particles.txt) | [STATIC-VERIFIED] | Porter: rename on pack. |

Checked:

- No light_environment entity (outdoor sun light comes from VRAD only).
- Lighting: LDR 4550252 B, HDR 0 B, 0 cubemaps, 13 overlays; checked 85 materials, 105 models, 532 static props, 65 sound refs, 24 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

No findings.

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 22 trigger_push (max speed 1000); 2 at ≥1000 u/s.
- 13 trigger_hurt; 7 deal ≥10000.
- 34 doors/movers/trains (max speed 350).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Outputs target CS:S-only entities the porter stripped | 1 target(s): 'ammogiver' ← trigger_multiple 'lvl1_glados_ammo' hammerid 460850 OnTrigger.Use (was game_player_equip) | [STATIC-VERIFIED] | Dead outputs, no effect in TF2 (e.g. weapon equips); porter could drop them too. |

Checked:

- Entity lump: 912 entities, ≈818 networked (edict-using, heuristic); plugin adds ≈14 button + 10 breakable glow sprites + 3 item orbs; +448 for 64 players ⇒ ≈1293 of 2048 edicts. BSP 131 MB, pakfile 699 files / 117 MB.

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

- Proposal: template-aware items in rlze_items (hook point_template OnEntitySpawned and resolve the carrier by name prefix) — 2 item(s) here depend on it.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
