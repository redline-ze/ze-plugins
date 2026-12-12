# ze_italy_town_v3_tf2 — static audit

Status: **PASS** · BLOCKER 0 · MAJOR 0 · MINOR 8

Source: `tf/maps/ze_italy_town_v3_tf2.bsp` on the VPS (89 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_italy_town_v3_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_italy_town_v3.bsp` (42 MB).
- FastDL `maps/ze_italy_town_v3_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

No findings.

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- func_button hammerid 14354 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- 5 func_button/func_rot_button (1 unnamed), 0 start locked, 2 single-use (wait -1); ignore_buttons lists 3. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 4 named weapon_* item(s); profile has 4 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | point_servercommand runs a non-allowlisted command: exec | 8 output(s), e.g. trigger_once 'Selector' hammerid 1071366 OnStartTouch -> 'exec italycfg/easy'; statements: 'exec italycfg/easy', 'exec italycfg/extr', 'exec italycfg/hard'. cfg/italycfg/easy.cfg (packed) sets 9 cvars/commands; outside allowlist and not ZR-inert: mp_roundtime \| cfg/italycfg/extr.cfg (packed) sets 8 cvars/commands; outside allowlist and not ZR-inert: none \| cfg/italycfg/hard.cfg (packed) sets 8 cvars/commands; outside allowlist and not ZR-inert: none | [NEEDS-INGAME] | A map-driven exec runs whatever the cfg holds with server rights; blank the Command in an entity patch (TF2 needs none of these CS:S/ZR settings). |

Checked:

- Spawns: 36 BLU (humans), 37 RED (zombies), 0 any-team.
- CS:S original: 36 CT, 37 T spawns.
- 1 filter_activator_tfteam (TeamNum {'2': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x62, exec x8 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Particle effect not found in any .pcf | 1 file(s) in /: explosion_huge; referenced by info_particle_system#460 'explopart' — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the .pcf and a maps/<map>_particles.txt manifest |
| MINOR | Packed world materials without $surfaceprop | 16 VMT(s), e.g. materials/goldeneyedecals/numbers/number4.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Cubemaps are packed under the pre-port map name | pak has materials/maps/ze_italy_town_v3; the engine looks up default cubemaps under materials/maps/ze_italy_town_v3_tf2/ | [NEEDS-INGAME] | Brushes keep their patched cubemaps; props/models fall back to the default cubemap. Porter: re-path or rebuild cubemaps (buildcubemaps). |

Checked:

- Lighting: LDR 6340632 B, HDR 0 B, 27 cubemaps, 0 overlays; checked 199 materials, 43 models, 402 static props, 15 sound refs, 1 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 3 trigger_hurt deal 150–7500/s (e.g. trigger_hurt 'nuke' hammerid 988); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 2 trigger_push (max speed 2000); 1 at ≥1000 u/s.
- 5 trigger_hurt; 1 deal ≥10000.
- 17 doors/movers/trains (max speed 100).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Duplicate hammerids | 3 ids, e.g. 1071342 | [STATIC-VERIFIED] | Harmless at runtime; confuses entity patches by hammerid. |
| MINOR | Outputs target entities missing in the CS:S original too | 1 target(s): 'llamafilter' ← math_counter 'ftlog2' hammerid 2725 OnHitMin.Disable (+1 more) | [STATIC-VERIFIED] | Pre-existing map bugs, same behaviour as CS:S; ignore unless a stage breaks. |

Checked:

- Entity lump: 619 entities, ≈592 networked (edict-using, heuristic); plugin adds ≈2 button + 7 breakable glow sprites + 4 item orbs; +448 for 64 players ⇒ ≈1053 of 2048 edicts. BSP 89 MB, pakfile 675 files / 79 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

No findings.

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 2 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | 'Use Opens' doors rely on +use | 1 func_door/func_door_rotating with spawnflag 256, e.g. func_door 'control_rocketlauncher' hammerid 572144 | [NEEDS-INGAME] | Only +use opens them (mapbridge forces tf_allow_player_use 1, addons/sourcemod/scripting/rlze_mapbridge.sp:536); confirm E opens them. |

Checked:

- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
