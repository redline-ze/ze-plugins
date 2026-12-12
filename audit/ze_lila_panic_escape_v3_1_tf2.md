# ze_lila_panic_escape_v3_1_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 2 · MINOR 15

Source: `tf/maps/ze_lila_panic_escape_v3_1_tf2.bsp` on the VPS (87 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_lila_panic_escape_v3_1_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_lila_panic_escape_v3_1.bsp` (48 MB).
- FastDL `maps/ze_lila_panic_escape_v3_1_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Templated items not present when rlze_items looks for them | 2 item(s): the point_template removes the carrier at map spawn (spawnflag 1 not set) and no logic_auto re-spawns it with preserved names (spawnflag 2) before the round-start resolve: dj_nade (point_template 'dj_temp' hammerid 217657 sf 2; no ForceSpawn found); Gun_Ammo (point_template 'Gun_Ammo_Temp' hammerid 462758 sf 2; no ForceSpawn found) | [STATIC-VERIFIED] | rlze_items resolves carriers by exact name once, 1 s after round start (addons/sourcemod/scripting/rlze_items.sp:808, 236-243); copies spawned later (or renamed &0001 without sf 2) are never tracked. Needs template support (see H). |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'Mod_Breakable' hammerid 215705 health 5000000 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'Mod_Breakable' hammerid 215708 health 5000000 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'Mod_Breakable' hammerid 215711 health 5000000 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'Mod_Breakable' hammerid 215731 health 5000000 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- boss counter `boss_hp`: min 0, max 120000, start 300; 10 modifier output(s): func_breakable 'boss_nade' hammerid 281990 OnHealthChanged -> Subtract(50) [damagefilter 'filter_zombies' = filter_activator_tfteam TeamNum 2]; func_physbox 'boss_break' hammerid 282006 OnHealthChanged -> Subtract(1) [debris collision (made shootable by sm_rlze_shootable_debris); damagefilter 'filter_zombies' = filter_activator_tfteam TeamNum 2]; trigger_multiple 'hp_to_boss' hammerid 282057 OnStartTouch -> Add(75); trigger_multiple 'hp_to_boss_lvl6' hammerid 282060 OnStartTouch -> Add(35); trigger_multiple 'hp_to_boss_lvl4' hammerid 282063 OnStartTouch -> Add(35); trigger_multiple 'hp_to_boss_lvl8' hammerid 282066 OnStartTouch -> Add(35) (+4 more)
- boss counter `heli_hp`: min 0, max 10000, start 2000; 3 modifier output(s): logic_relay 'Secret_Encoder' hammerid 56922 OnTrigger -> Subtract(10000); prop_dynamic 'Chopper_Model' hammerid 340232 OnHealthChanged -> Subtract(1) [prop_dynamic health 0: takes no damage unless the map sets health later]; trigger_once 'ZE_Trigger_Extreme' hammerid 370363 OnStartTouch -> Subtract(10000)
- boss breakable `boss_break`: func_physbox, health 900000000, spawnflags 57344, material 2, damagefilter 'filter_zombies' = filter_activator_tfteam TeamNum 2, debris→shootable
- boss breakable `boss_nade`: func_breakable, health 999999, spawnflags 1024, material 10, damagefilter 'filter_zombies' = filter_activator_tfteam TeamNum 2
- 29 func_button/func_rot_button (6 unnamed), 0 start locked, 21 single-use (wait -1); ignore_buttons lists 5. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 7 named weapon_* item(s); profile has 7 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | point_servercommand runs a non-allowlisted command: mp_flashlight | 1 output(s), e.g. logic_auto hammerid 210550 OnMapSpawn -> 'mp_flashlight 1'; statements: 'mp_flashlight 1' | [STATIC-VERIFIED] | mapbridge forces mp_flashlight 1 (addons/sourcemod/scripting/rlze_mapbridge.sp:537); a map setting it to 0 turns flashlights off mid-round. Drop it in an entity patch. |
| MINOR | CS:S/ZR server commands left in the map (unknown in TF2, no effect) | 13 statement(s): mp_freezetime 4, zr_infect_mzombie_ratio 5, zr_infect_mzombie_ratio 6, zr_infect_mzombie_ratio 7, zr_infect_mzombie_respawn 1, zr_infect_spawntime_max 10, zr_infect_spawntime_min 10, zr_respawn_delay 1 | [STATIC-VERIFIED] | The current porter drops these (SERVERCMD_INERT_PREFIXES); harmless console noise until re-ported. |

Checked:

- 2x env_hudhint.
- 2x game_score.
- Spawns: 32 BLU (humans), 32 RED (zombies), 0 any-team.
- CS:S original: 32 CT, 32 T spawns.
- 3 filter_activator_tfteam (TeamNum {'3': 1, '2': 2}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x141, zr_infect_mzombie_ratio x8, mp_roundtime x1, zr_infect_mzombie_respawn x1, zr_respawn_delay x1, zr_infect_spawntime_min x1, zr_infect_spawntime_max x1, mp_flashlight x1, mp_freezetime x1 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Missing texture ($basetexture) | 2 file(s) in materials/decals: decalstreet005a.vtf, prodpipestain01.vtf; referenced by materials/decals/decalstreet005a.vmt [$basetexture] (+1 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Particle effect not found in any .pcf | 4 file(s) in /: env_fire_medium, explosion_huge, fire_large_01, fire_large_02; referenced by info_particle_system#53 'explosion' (+7 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the .pcf and a maps/<map>_particles.txt manifest |
| MINOR | Missing sound file (silent) | 1 file(s) in sound/lila: smb_powerup.wav; referenced by ambient_generic#671 'boss_spawnsound' hammerid 282075 [message] — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack it or add it to FastDL |
| MINOR | Missing texture ($envmap) | 1 file(s) in materials/environment maps: cs_office.vtf; referenced by materials/decals/offwhtbrda.vmt [$envmap] (+1 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Packed world materials without $surfaceprop | 21 VMT(s), e.g. materials/decals/decalstreet005a.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Packed particle manifest has the pre-port map name | maps/ze_lila_panic_escape_v3_1_particles.txt (engine loads maps/ze_lila_panic_escape_v3_1_tf2_particles.txt) | [STATIC-VERIFIED] | Porter: rename on pack. |

Checked:

- Lighting: LDR 2720656 B, HDR 0 B, 0 cubemaps, 2 overlays; checked 152 materials, 77 models, 455 static props, 66 sound refs, 29 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 1 trigger_hurt deal 2001–2001/s (e.g. trigger_hurt 'Knife_Zombieboss_Hurt2' hammerid 415404); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: materials/metal/metalladder001a.vmt; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 24 trigger_push (max speed 1100); 1 at ≥1000 u/s.
- 17 trigger_hurt; 8 deal ≥10000.
- 19 doors/movers/trains (max speed 400).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Outputs target CS:S-only entities the porter stripped | 1 target(s): 'map_ammo' ← trigger_multiple 'hp_to_boss' hammerid 282057 OnStartTouch.use (+1 more) (was game_player_equip) | [STATIC-VERIFIED] | Dead outputs, no effect in TF2 (e.g. weapon equips); porter could drop them too. |

Checked:

- Entity lump: 1099 entities, ≈1000 networked (edict-using, heuristic); plugin adds ≈24 button + 28 breakable glow sprites + 7 item orbs; +448 for 64 players ⇒ ≈1507 of 2048 edicts. BSP 87 MB, pakfile 524 files / 80 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | CS:S round time command not translated | logic_auto hammerid 210550 OnMapSpawn -> 'mp_roundtime 9' (minutes, CS:S); TF2 ignores it, so sm_rlze_default_roundtime 900 s applies | [STATIC-VERIFIED] | The current porter rewrites it to roundtime_new 540; re-port or entity-patch. |

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 6 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Map uses game_ui (CS:S item/vehicle controls) | game_ui 'Knife_Zombieboss_UI' hammerid 421125, game_ui 'dj_ui' hammerid 26586 | [NEEDS-INGAME] | game_ui exists in TF2, but rlze_items drives item use itself; check these controls still respond. |

Checked:

- Proposal: template-aware items in rlze_items (hook point_template OnEntitySpawned and resolve the carrier by name prefix) — 2 item(s) here depend on it.
- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
