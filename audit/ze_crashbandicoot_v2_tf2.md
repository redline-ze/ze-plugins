# ze_crashbandicoot_v2_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 4 · MINOR 11

Source: `tf/maps/ze_crashbandicoot_v2_tf2.bsp` on the VPS (108 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_crashbandicoot_v2_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_crashbandicoot_v2.bsp` (115 MB).
- FastDL `maps/ze_crashbandicoot_v2_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Templated items not present when rlze_items looks for them | 1 item(s): the point_template removes the carrier at map spawn (spawnflag 1 not set) and no logic_auto re-spawns it with preserved names (spawnflag 2) before the round-start resolve: super_tappo (point_template 'template_omenatykki' hammerid 432259 sf 2; no ForceSpawn found) | [STATIC-VERIFIED] | rlze_items resolves carriers by exact name once, 1 s after round start (addons/sourcemod/scripting/rlze_items.sp:808, 236-243); copies spawned later (or renamed &0001 without sf 2) are never tracked. Needs template support (see H). |
| MINOR | Boss-like breakable missing from boss_breakables | func_physbox 'nitro' hammerid 186669 health 100000 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_physbox 'tnt1' hammerid 186684 health 100000 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_physbox_multiplayer 'ukauka_phys' hammerid 369981 health 100000 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- boss counter `dynamic_hp`: min 1, max 6, start 1; 34 modifier output(s): func_physbox_multiplayer 'green_phys' hammerid 252447 OnDamaged -> Add(1); logic_case 'pelaajat_max40_case' hammerid 252450 OnCase01 -> SetHitMax(20); logic_case 'pelaajat_max40_case' hammerid 252450 OnCase02 -> SetHitMax(40); logic_case 'pelaajat_max40_case' hammerid 252450 OnCase03 -> SetHitMax(60); logic_case 'pelaajat_max40_case' hammerid 252450 OnCase04 -> SetHitMax(80); logic_case 'pelaajat_max40_case' hammerid 252450 OnCase05 -> SetHitMax(100) (+28 more)
- boss counter `dynamic_hp1`: min 1, max 6, start 1; 34 modifier output(s): logic_case 'pelaajat_max40_case1' hammerid 326922 OnCase01 -> SetHitMax(20); logic_case 'pelaajat_max40_case1' hammerid 326922 OnCase02 -> SetHitMax(40); logic_case 'pelaajat_max40_case1' hammerid 326922 OnCase03 -> SetHitMax(60); logic_case 'pelaajat_max40_case1' hammerid 326922 OnCase04 -> SetHitMax(80); logic_case 'pelaajat_max40_case1' hammerid 326922 OnCase05 -> SetHitMax(100); logic_case 'pelaajat_max40_case1' hammerid 326922 OnCase06 -> SetHitMax(120) (+28 more)
- boss counter `dynamic_hp_output`: min 1, max 6, start 1; 1 modifier output(s): path_track 'particle2_t3' hammerid 252444 OnPass -> Add(1)
- boss counter `dynamic_hp_output1`: min 1, max 6, start 1; 2 modifier output(s): math_counter 'dynamic_HP1' hammerid 326928 OnHitMax -> Add(1); func_physbox_multiplayer 'ukauka_phys' hammerid 369981 OnBreak -> Add(6)
- 22 func_button/func_rot_button (14 unnamed), 0 start locked, 14 single-use (wait -1); ignore_buttons lists 1. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin: 3 server say message(s) match the stage-clear regex, e.g. `say LEVEL COMPLETED!!`.
- CS:S original had 1 named weapon_* item(s); profile has 1 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | point_clientcommand sends commands TF2 may refuse | verbs: cl_radaralpha | [NEEDS-INGAME] | TF2 only runs FCVAR_SERVER_CAN_EXECUTE commands from the server; check each effect (overlays, fov...) in game. |

Checked:

- 1x game_score.
- 1x point_clientcommand.
- Spawns: 32 BLU (humans), 32 RED (zombies), 0 any-team.
- CS:S original: 32 CT, 32 T spawns.
- 2 filter_activator_tfteam (TeamNum {'2': 1, '3': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x58 (all checked against the porter allowlist).
- point_clientcommand verbs: cl_radaralpha x2.

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Model material missing (purple/black model) | 1 file(s) in materials/3d/crash: none.vmt; referenced by models/3d/crash/crash.mdl (1 $cdmaterials dirs tried) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the model's VMT/VTF |
| MAJOR | Model material missing (purple/black model) | 1 file(s) in materials/models/crash: milflr002.vmt; referenced by models/crash/linna.mdl (1 $cdmaterials dirs tried) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the model's VMT/VTF |
| MAJOR | Missing texture ($basetexture) | 2 file(s) in materials/decals: arrowlf.vtf, arrowrt.vtf; referenced by materials/decals/arrowlf.vmt [$basetexture] (+1 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Collision model (.phy) missing | 3 file(s) in models/crash: lab_pylvas.phy, teltta.phy, toxic.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Particle effect not found in any .pcf | 1 file(s) in /: explosion_huge; referenced by info_particle_system#1108 'boss2_lattia' — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the .pcf and a maps/<map>_particles.txt manifest |
| MINOR | Packed world materials without $surfaceprop | 19 VMT(s), e.g. materials/watersource/water/water_invis.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Packed particle manifest has the pre-port map name | maps/ze_crashbandicoot_v1fix_particles.txt (engine loads maps/ze_crashbandicoot_v2_tf2_particles.txt) | [STATIC-VERIFIED] | Porter: rename on pack. |
| MINOR | Packed particle manifest has the pre-port map name | maps/ze_crashbandicoot_v2_particles.txt (engine loads maps/ze_crashbandicoot_v2_tf2_particles.txt) | [STATIC-VERIFIED] | Porter: rename on pack. |

Checked:

- Lighting: LDR 9722012 B, HDR 0 B, 0 cubemaps, 10 overlays; checked 191 materials, 30 models, 101 static props, 55 sound refs, 70 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 2 trigger_hurt deal 1000–1000/s (e.g. trigger_hurt 'nitro_phys_hurt' hammerid 186674); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 25 trigger_push (max speed 5000); 12 at ≥1000 u/s.
- 38 trigger_hurt; 6 deal ≥10000.
- 48 doors/movers/trains (max speed 400).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Outputs target entities missing in the CS:S original too | 2 target(s): 'difficulty' ← func_button hammerid 66041 OnPressed.setzombiedamagemultiplier (+8 more); 'ukauka_healer' ← logic_compare 'ukauka_compare' hammerid 315030 OnEqualTo.Disable | [STATIC-VERIFIED] | Pre-existing map bugs, same behaviour as CS:S; ignore unless a stage breaks. |

Checked:

- Entity lump: 1346 entities, ≈1215 networked (edict-using, heuristic); plugin adds ≈21 button + 14 breakable glow sprites + 1 item orbs; +448 for 64 players ⇒ ≈1699 of 2048 edicts. BSP 108 MB, pakfile 778 files / 86 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

No findings.

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 5 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161); 3 stage-clear say message(s) → stage auto-win
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

No findings.

Checked:

- Proposal: template-aware items in rlze_items (hook point_template OnEntitySpawned and resolve the carrier by name prefix) — 1 item(s) here depend on it.
- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
