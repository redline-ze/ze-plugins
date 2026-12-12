# ze_minecraft_adventure_v1_2c_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 2 · MINOR 22

Source: `tf/maps/ze_minecraft_adventure_v1_2c_tf2.bsp` on the VPS (83 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_minecraft_adventure_v1_2c_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_minecraft_adventure_v1_2c.bsp` (79 MB).
- FastDL `maps/ze_minecraft_adventure_v1_2c_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Templated items not present when rlze_items looks for them | 9 item(s): the point_template removes the carrier at map spawn (spawnflag 1 not set) and no logic_auto re-spawns it with preserved names (spawnflag 2) before the round-start resolve: cave1_secret_dgl_sword (point_template 'sword_template' hammerid 1578133 sf 2; ForceSpawn from trigger_once hammerid 606009 OnTrigger delay 0; ForceSpawn from trigger_once 'stage_trigger' hammerid 761767 OnTrigger delay 0.05); heal1_gun (point_template 'heal1_template' hammerid 1216946 sf 2; ForceSpawn from trigger_once 'stage_trigger' hammerid 761767 OnTrigger delay 1; ForceSpawn from trigger_once 'stage_trigger' … (full list in results.csv) | [STATIC-VERIFIED] | rlze_items resolves carriers by exact name once, 1 s after round start (addons/sourcemod/scripting/rlze_items.sp:808, 236-243); copies spawned later (or renamed &0001 without sf 2) are never tracked. Needs template support (see H). |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'river_wood_break2' hammerid 94505 health 99999999 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'river_wood_break4' hammerid 94618 health 99999999 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'river_wood_break6' hammerid 94636 health 99999999 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'cave2_obs1' hammerid 120651 health 1700 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'cave2_obs2' hammerid 121120 health 1700 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'cave2_obs3' hammerid 123937 health 2000 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'cave2_obs4' hammerid 126294 health 1700 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'cave2_obs5' hammerid 134096 health 1700 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'cave2_obs6' hammerid 134110 health 1700 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'cave2_obs7' hammerid 135334 health 1700 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'cave2_obs8' hammerid 135404 health 1700 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- boss counter `boss2_hp`: min 0, max 1000, start 100; 5 modifier output(s): trigger_teleport 'stronghold_tele' hammerid 968277 OnStartTouch -> Add(16); trigger_multiple 'end_hetrigger' hammerid 234099 OnStartTouch -> Subtract(20); trigger_multiple 'end_hetrigger' hammerid 234099 OnStartTouch -> Subtract(20); trigger_multiple 'end_hetrigger' hammerid 234099 OnStartTouch -> Subtract(20); math_counter 'boss2_hp_backup' hammerid 1036187 OnGetValue -> Add()
- boss counter `boss2_hp_backup`: min 0, max 0, start 100; 1 modifier output(s): trigger_teleport 'stronghold_tele' hammerid 968277 OnStartTouch -> Add(16)
- boss counter `boss2_hp_iterations`: min 0, max 10, start 10; 1 modifier output(s): math_counter 'boss2_hp' hammerid 1036189 OnHitMin -> Subtract(1)
- boss counter `boss_hp`: min 0, max 1500, start 150; 7 modifier output(s): trigger_multiple 'nether_boss_addhp' hammerid 177122 OnStartTouch -> Add(37); trigger_multiple 'nether_hetrigger' hammerid 234099 OnStartTouch -> Subtract(20); trigger_multiple 'nether_hetrigger' hammerid 234099 OnStartTouch -> Subtract(20); trigger_multiple 'nether_hetrigger' hammerid 234099 OnStartTouch -> Subtract(20); math_counter 'boss_hp_backup' hammerid 214057 OnGetValue -> Add(); func_breakable 'nether_boss_hitbox' hammerid 1504915 OnHealthChanged -> Subtract(1) (+1 more)
- boss counter `boss_hp_backup`: min 0, max 0, start 100; 1 modifier output(s): trigger_multiple 'nether_boss_addhp' hammerid 177122 OnStartTouch -> Add(37)
- boss counter `boss_hp_iterations`: min 0, max 10, start 10; 1 modifier output(s): math_counter 'boss_hp' hammerid 214055 OnHitMin -> Subtract(1)
- boss counter `stronghold_final_boss_hp`: min 0, max 1000, start 50; 3 modifier output(s): trigger_teleport 'end_tele3' hammerid 1833927 OnStartTouch -> Add(50); func_breakable 'stronghold_final_hitbox' hammerid 1859297 OnHealthChanged -> Subtract(1); trigger_multiple 'stronghold_final_hetrigger' hammerid 234099 OnStartTouch -> Subtract(55)
- boss breakable `end_bosshitbox`: func_breakable, health 99999999999999, spawnflags 0, material 2
- boss breakable `nether_boss_hitbox`: func_breakable, health 99999999999999, spawnflags 0, material 2
- boss breakable `stronghold_final_hitbox`: func_breakable, health 99999999999999, spawnflags 0, material 10
- 33 func_button/func_rot_button (13 unnamed), 0 start locked, 6 single-use (wait -1); ignore_buttons lists 8. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 22 named weapon_* item(s); profile has 22 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | point_servercommand runs a non-allowlisted command: exec | 2 output(s), e.g. logic_auto hammerid 968260 OnMapSpawn -> 'exec minecraftconfig'; statements: 'exec MinecraftDisableSkins', 'exec minecraftconfig'. cfg/minecraftdisableskins.cfg: not packed (exec fails unless the server has it) \| cfg/minecraftconfig.cfg (packed) sets 22 cvars/commands; outside allowlist and not ZR-inert: alias | [NEEDS-INGAME] | A map-driven exec runs whatever the cfg holds with server rights; blank the Command in an entity patch (TF2 needs none of these CS:S/ZR settings). |
| MINOR | point_clientcommand sends commands TF2 may refuse | verbs: r_screenoverlay | [NEEDS-INGAME] | TF2 only runs FCVAR_SERVER_CAN_EXECUTE commands from the server; check each effect (overlays, fov...) in game. |

Checked:

- 10x env_hudhint.
- 2x game_score.
- 1x point_clientcommand.
- Spawns: 32 BLU (humans), 32 RED (zombies), 0 any-team.
- CS:S original: 32 CT, 32 T spawns.
- 2 filter_activator_tfteam (TeamNum {'2': 1, '3': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x123, exec x2, phys_pushscale x1, sm_slay x1, sm_csay x1 (all checked against the porter allowlist).
- point_clientcommand verbs: r_screenoverlay x4.

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Missing material (purple/black checker) (screen overlay) | 1 file(s) in materials: none.vmt; referenced by trigger_multiple#1391 'stronghold_final_trigger_overlay' [r_screenoverlay] — not in TF2, the pakfile or the CS:S VPK (custom content) | [NEEDS-INGAME] | Pack the VMT and its VTFs |
| MINOR | Collision model (.phy) missing | 8 file(s) in models/cuniczek/minecraft: blockbush.phy, blockbushdesert.phy, blockbushtree.phy, blockchunkcastle2.phy, blockchunkfence.phy, blockshroom.phy, blockshroom2.phy, blocktorch.phy; referenced by prop_dynamic#1207 'stronghold_final_lightt', prop_dynamic#1479 'stronghold_final_lightt', prop_static (+1 more) — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Missing sound file (silent) | 1 file(s) in /: soundscript:Flashbang.Explode; referenced by func_door_rotating#737 'cave1_secret_sword' hammerid 1067763 [noise1] — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack it or add it to FastDL |
| MINOR | Packed world materials without $surfaceprop | 33 VMT(s), e.g. materials/maps/ze_minecraft_adventure_v1_2c/dev/dev_blendmeasure_wvt_patch.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Cubemaps are packed under the pre-port map name | pak has materials/maps/ze_minecraft_adventure_v1_2c; the engine looks up default cubemaps under materials/maps/ze_minecraft_adventure_v1_2c_tf2/ | [NEEDS-INGAME] | Brushes keep their patched cubemaps; props/models fall back to the default cubemap. Porter: re-path or rebuild cubemaps (buildcubemaps). |
| MINOR | Packed particle manifest has the pre-port map name | maps/ze_minecraft_adventure_v1_2c_particles.txt (engine loads maps/ze_minecraft_adventure_v1_2c_tf2_particles.txt) | [STATIC-VERIFIED] | Porter: rename on pack. |

Checked:

- Lighting: LDR 5122736 B, HDR 0 B, 12 cubemaps, 0 overlays; checked 130 materials, 74 models, 1408 static props, 34 sound refs, 186 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 10 trigger_hurt deal 200–1000/s (e.g. trigger_hurt 'stage1_random' hammerid 11939); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: materials/ennergy/minecraft/ladder.vmt; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 20 trigger_push (max speed 1000); 2 at ≥1000 u/s.
- 30 trigger_hurt; 4 deal ≥10000.
- 41 doors/movers/trains (max speed 400).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Edict estimate close to 2048 on a full server | ≈1889 | [NEEDS-INGAME] | Watch for 'ED_Alloc: no free edicts' on a full server. |
| MINOR | Duplicate hammerids | 2 ids, e.g. 248986 | [STATIC-VERIFIED] | Harmless at runtime; confuses entity patches by hammerid. |
| MINOR | Outputs target entities missing in the CS:S original too | 1 target(s): 'end_bosstele' ← logic_relay 'end_bossup' hammerid 2048856 OnTrigger.Disable | [STATIC-VERIFIED] | Pre-existing map bugs, same behaviour as CS:S; ignore unless a stage breaks. |

Checked:

- Entity lump: 1510 entities, ≈1363 networked (edict-using, heuristic); plugin adds ≈25 button + 31 breakable glow sprites + 22 item orbs; +448 for 64 players ⇒ ≈1889 of 2048 edicts. BSP 83 MB, pakfile 899 files / 66 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

No findings.

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 4 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

No findings.

Checked:

- Proposal: template-aware items in rlze_items (hook point_template OnEntitySpawned and resolve the carrier by name prefix) — 9 item(s) here depend on it.
- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
