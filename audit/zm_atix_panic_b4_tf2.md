# zm_atix_panic_b4_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 1 · MINOR 3

Source: `tf/maps/zm_atix_panic_b4_tf2.bsp` on the VPS (36 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/zm_atix_panic_b4_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `zm_atix_panic_b4.bsp` (11 MB).
- FastDL `maps/zm_atix_panic_b4_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

No findings.

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- 12 func_button/func_rot_button (12 unnamed), 0 start locked, 0 single-use (wait -1); ignore_buttons lists 0. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 0 named weapon_* item(s); profile has 0 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

No findings.

Checked:

- 1x game_score.
- Spawns: 44 BLU (humans), 60 RED (zombies), 0 any-team.
- CS:S original: 44 CT, 60 T spawns.
- point_servercommand verbs: say x1 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/skybox: trainup.vtf; referenced by materials/skybox/train_hdrup.vmt [$basetexture] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/cs_office: railing_stairs2.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Packed world materials without $surfaceprop | 22 VMT(s), e.g. materials/decals/offpapers04.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Cubemaps are packed under the pre-port map name | pak has materials/maps/zm_atix_panic_b4; the engine looks up default cubemaps under materials/maps/zm_atix_panic_b4_tf2/ | [NEEDS-INGAME] | Brushes keep their patched cubemaps; props/models fall back to the default cubemap. Porter: re-path or rebuild cubemaps (buildcubemaps). |

Checked:

- Lighting: LDR 2223256 B, HDR 2223256 B, 19 cubemaps, 0 overlays; checked 161 materials, 21 models, 39 static props, 17 sound refs, 0 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

No findings.

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 1 trigger_hurt; 0 deal ≥10000.
- 1 doors/movers/trains (max speed 40).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

No findings.

Checked:

- Entity lump: 350 entities, ≈336 networked (edict-using, heuristic); plugin adds ≈12 button + 29 breakable glow sprites + 0 item orbs; +448 for 64 players ⇒ ≈825 of 2048 edicts. BSP 36 MB, pakfile 386 files / 29 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

No findings.

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 1 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161); ZM mode: survivors win when the round timer runs out (addons/sourcemod/scripting/rlze_core.sp:1722)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

No findings.

Checked:

- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
