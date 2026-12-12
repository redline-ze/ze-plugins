# ze_nuke_v2_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 1 · MINOR 15

Source: `tf/maps/ze_nuke_v2_tf2.bsp` on the VPS (149 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_nuke_v2_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `ze_nuke_v2.bsp` (20 MB).
- FastDL `maps/ze_nuke_v2_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Button starts locked and nothing unlocks it (same in CS:S) | func_button 'gen elec 2' hammerid 3524 spawnflags 2560; no Unlock output targets it, also locked in the original | [STATIC-VERIFIED] | Dead content in the original map; no action. |
| MINOR | Button starts locked and nothing unlocks it (same in CS:S) | func_button 'gen elec 3' hammerid 3527 spawnflags 2560; no Unlock output targets it, also locked in the original | [STATIC-VERIFIED] | Dead content in the original map; no action. |

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- func_button 'gen elec 1' hammerid 3521 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button 'gen elec 2' hammerid 3524 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button 'gen elec 3' hammerid 3527 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- 3 func_button/func_rot_button (0 unnamed), 2 start locked, 3 single-use (wait -1); ignore_buttons lists 0. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 0 named weapon_* item(s); profile has 0 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

No findings.

Checked:

- Spawns: 30 BLU (humans), 30 RED (zombies), 0 any-team.
- CS:S original: 30 CT, 30 T spawns.
- 2 filter_activator_tfteam (TeamNum {'2': 1, '3': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x16, mp_roundtime x1 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Missing texture ($basetexture) | 5 file(s) in materials/decals: arrowrt.vtf, prodpipestain01.vtf, sitea.vtf, siteb.vtf, target.vtf; referenced by materials/decals/arrowrt.vmt [$basetexture] (+4 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Missing material (purple/black checker) (broken-glass overlay) | 1 file(s) in materials/glass: offwndwb_break.vmt; referenced by materials/glass/offwndwb.vmt [$crackmaterial] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VMT and its VTFs from the CS:S VPK |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/cs_assault: ladder_tall.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/de_nuke: railing_catwalk.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Missing sound file (silent) | 6 file(s) in sound/custom: elsa3.mp3, fairy3.mp3, fairymain3.mp3, fantasmic3.mp3, finaldest3.mp3, kinslayer3.mp3; referenced by ambient_generic#1003 'titania' hammerid 25593 [message] (+5 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack it or add it to FastDL |
| MINOR | Missing texture ($iris) | 2 file(s) in materials/models/hostages: pupil_l.vtf, pupil_r.vtf; referenced by materials/models/hostages/eyeball_l.vmt [$iris] (model models/props/de_train/de_train_securityguard.mdl) (+1 more) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Soundscapes not defined in TF2 (ambient audio silent) | 20 name(s): nuke.abomb, nuke.bbomb, nuke.catwalk, nuke.computerroom, nuke.ctalley, nuke.ctcourtyard ... | [STATIC-VERIFIED] | Pack scripts/soundscapes_ze_nuke_v2_tf2.txt with the CS:S definitions (porter). |
| MINOR | Packed world materials without $surfaceprop | 46 VMT(s), e.g. materials/cs_assault/assault_crate_decal_1.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Cubemaps are packed under the pre-port map name | pak has materials/maps/ze_nuke_v1_2_2; the engine looks up default cubemaps under materials/maps/ze_nuke_v2_tf2/ | [NEEDS-INGAME] | Brushes keep their patched cubemaps; props/models fall back to the default cubemap. Porter: re-path or rebuild cubemaps (buildcubemaps). |

Checked:

- Lighting: LDR 2402892 B, HDR 0 B, 41 cubemaps, 266 overlays; checked 461 materials, 222 models, 687 static props, 22 sound refs, 0 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 1 trigger_hurt deal 5000–5000/s (e.g. trigger_hurt 'afk killer' hammerid 3545); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 7 trigger_push (max speed 500); 0 at ≥1000 u/s.
- 4 trigger_hurt; 1 deal ≥10000.
- 4 doors/movers/trains (max speed 90).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Duplicate hammerids | 3 ids, e.g. 2615 | [STATIC-VERIFIED] | Harmless at runtime; confuses entity patches by hammerid. |

Checked:

- Entity lump: 1045 entities, ≈1019 networked (edict-using, heuristic); plugin adds ≈3 button + 49 breakable glow sprites + 0 item orbs; +448 for 64 players ⇒ ≈1519 of 2048 edicts. BSP 149 MB, pakfile 2026 files / 140 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Fewer BLU spawns than a full server | 30 BLU/any spawns (CS:S original had 30 CT); every player starts BLU (addons/sourcemod/scripting/rlze_core.sp:492-500); tf_avoidteammates 1 (addons/sourcemod/scripting/rlze_core.sp:281) lets teammates overlap | [NEEDS-INGAME] | Check a full server spawns without anyone stuck in world geometry. |
| MINOR | CS:S round time command not translated | logic_auto hammerid 3309 OnMapSpawn -> 'mp_roundtime 6' (minutes, CS:S); TF2 ignores it, so sm_rlze_default_roundtime 900 s applies | [STATIC-VERIFIED] | The current porter rewrites it to roundtime_new 360; re-port or entity-patch. |

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 2 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | 'Use Opens' doors rely on +use | 5 func_door/func_door_rotating with spawnflag 256, e.g. func_door_rotating 'door_reactoral' hammerid 2802, func_door_rotating 'door_reactorar' hammerid 2807, func_door_rotating 'door_reactorbr' hammerid 2814, func_door_rotating 'door_reactorbl' hammerid 2819 | [NEEDS-INGAME] | Only +use opens them (mapbridge forces tf_allow_player_use 1, addons/sourcemod/scripting/rlze_mapbridge.sp:536); confirm E opens them. |

Checked:

- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
