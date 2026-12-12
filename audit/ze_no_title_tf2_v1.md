# ze_no_title_tf2_v1 — static audit

Status: **PASS** · BLOCKER 0 · MAJOR 0 · MINOR 2

Source: `tf/maps/ze_no_title_tf2_v1.bsp` on the VPS (40 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/ze_no_title_tf2_v1.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- FastDL `maps/ze_no_title_tf2_v1.bsp.bz2` unpacks byte-identical to the live BSP.

Unresolved:

- No original CS:S BSP found on the VPS for this map (TF2-native or source missing): CS:S diffs in C/E are N/A.

## B. Profile ↔ BSP

No findings.

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- boss counter `st2_boss_hp`: min 0, max 30000, start 500; 2 modifier output(s): trigger_multiple 'st2_boss_hp_counter' hammerid 13957 OnStartTouch -> Add(500); func_breakable 'st2_boss' hammerid 14481 OnHealthChanged -> Subtract(1) [damagefilter 'zombie' = filter_activator_tfteam TeamNum 2]
- boss breakable `st2_boss`: func_breakable, health 99999999, spawnflags 0, material 8, damagefilter 'zombie' = filter_activator_tfteam TeamNum 2
- 7 func_button/func_rot_button (0 unnamed), 0 start locked, 0 single-use (wait -1); ignore_buttons lists 2. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin: 2 server say message(s) match the stage-clear regex, e.g. `say ***STAGE 1 Complete***`.

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

No findings.

Checked:

- 2x game_text.
- Spawns: 32 BLU (humans), 32 RED (zombies), 0 any-team.
- 2 filter_activator_tfteam (TeamNum {'3': 1, '2': 1}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x93 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Packed world materials without $surfaceprop | 3 VMT(s), e.g. materials/tools/toolstrigger.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |

Checked:

- Lighting: LDR 13684704 B, HDR 0 B, 0 cubemaps, 0 overlays; checked 26 materials, 0 models, 0 static props, 6 sound refs, 0 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 21 trigger_hurt deal 200–2000/s (e.g. trigger_hurt 'st1_fall1_hm' hammerid 1758); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 1 (none set): TF2 hull 48x82 (duck 62) scaled → ≈48 wide, 82.0 tall, 62.0 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 2 trigger_push (max speed 600); 0 at ≥1000 u/s.
- 46 trigger_hurt; 22 deal ≥10000.
- 10 doors/movers/trains (max speed 1000).

Unresolved:

- Gaps between 32 and 48 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

No findings.

Checked:

- Entity lump: 389 entities, ≈358 networked (edict-using, heuristic); plugin adds ≈5 button + 0 breakable glow sprites + 0 item orbs; +448 for 64 players ⇒ ≈811 of 2048 edicts. BSP 40 MB, pakfile 65 files / 37 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

No findings.

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 2 map output(s) fire a BLU game_round_win (e.g. trigger_once 'st1_clear_tri' hammerid 8434 OnTrigger); 22 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161); 2 stage-clear say message(s) → stage auto-win
- Setup time: sm_rlze_setup_time = 16.0.

## H. Plugin-side

No findings.

Checked:

- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No cubemaps compiled.
