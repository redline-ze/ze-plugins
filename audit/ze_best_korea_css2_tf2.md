# ze_best_korea_css2_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 3 · MINOR 15

Source: `tf/maps/ze_best_korea_css2_tf2.bsp` on the VPS (172 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Live BSP has no map profile in the repo | tf/maps/ze_best_korea_css2_tf2.bsp exists on the VPS (and on FastDL); no addons/sourcemod/configs/redline_ze/maps/ze_best_korea_css2_tf2.cfg in git (a profile exists only in the VPS configs dir) | [STATIC-VERIFIED] | Commit the profile (port_work copy) and run validate_profiles.py, or drop the map from rotation. |

Checked:

- Original CS:S BSP: `ze_best_korea_css2.bsp` (88 MB).
- FastDL `maps/ze_best_korea_css2_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Ported item is missing from the profile | logic_relay 'i_ikea_castlebox_pistol_rlze_pickup' + carrier 'i_ikea_castlebox_pistol' are in the BSP but not in the profile items block | [STATIC-VERIFIED] | Add the item block (the porter generates it) or the item never works. |
| MAJOR | Templated CS:S item was not ported | weapon_glock 'i_ikea_castlebox_pistol' hammerid 513845 is spawned by a point_template in the original | [STATIC-VERIFIED] | Templated items are unsupported (rlze_items:239); needs plugin support or a manual port. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 's3_gachi_gape_breaks' hammerid 497101 health 1000 (outputs into a math_counter) | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_breakable 'babyrush_breakbosswall' hammerid 29259 health 1000 | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_physbox 'i_nkhead_hp' hammerid 93688 health 1000000 | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |
| MINOR | Boss-like breakable missing from boss_breakables | func_physbox 'i_nksoldier_hp' hammerid 37234 health 1200 | [NEEDS-INGAME] | If it is a boss hitbox, add it to boss_breakables so it gets the boss HUD and no barrier glow. |

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- 12 func_button/func_rot_button (10 unnamed), 0 start locked, 1 single-use (wait -1); ignore_buttons lists 0. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin: 9 server say message(s) match the stage-clear regex, e.g. `say ***STAGE 3 WON***`.
- CS:S original had 1 named weapon_* item(s); profile has 0 item(s).

Unresolved:

- Profile checks ran against no profile; the live server uses a VPS-only cfg that this audit did not read.
- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | point_clientcommand sends commands TF2 may refuse | verbs: r_screenoverlay | [NEEDS-INGAME] | TF2 only runs FCVAR_SERVER_CAN_EXECUTE commands from the server; check each effect (overlays, fov...) in game. |

Checked:

- 1x game_text.
- 1x game_score.
- 1x point_clientcommand.
- Spawns: 32 BLU (humans), 32 RED (zombies), 0 any-team.
- CS:S original: 32 CT, 32 T spawns.
- 7 filter_activator_tfteam (TeamNum {'3': 5, '2': 2}); TeamNum 2 = RED = zombies, 3 = BLU = humans, same numbers as CS:S T/CT (addons/sourcemod/scripting/rlze_core.sp:718 turns the infected RED).
- point_servercommand verbs: say x236, sv_airaccelerate x5, roundtime_new x1 (all checked against the porter allowlist).
- point_clientcommand verbs: r_screenoverlay x5.

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Missing material (purple/black checker) (screen overlay) | 1 file(s) in materials/luffaren: xxx_none_xxx.vmt; referenced by logic_case#68 'overlay_case' [r_screenoverlay] — not in TF2, the pakfile or the CS:S VPK (custom content) | [NEEDS-INGAME] | Pack the VMT and its VTFs |
| MINOR | Missing material (purple/black checker) (broken-glass overlay) | 1 file(s) in materials/glass: offwndwb_break.vmt; referenced by materials/glass/offwndwb.vmt [$crackmaterial] — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VMT and its VTFs from the CS:S VPK |
| MINOR | Missing sound file (silent) | 1 file(s) in sound/player: heartbeatloop.wav; referenced by func_movelinear#772 'babyrush_babymover' hammerid 110049 [startsound] — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack it or add it to FastDL |
| MINOR | Missing texture ($envmap) | 1 file(s) in materials/environment maps: metal_generic_002.vtf; referenced by materials/metal/hr_metal/hr_metal_panel_002.vmt [$envmap] (+2 more) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VTF |
| MINOR | Missing texture ($envmapmask) | 1 file(s) in materials/buildings: concrete01_ref.vtf; referenced by materials/buildings/concrete01.vmt [$envmapmask] — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VTF |
| MINOR | Packed world materials without $surfaceprop | 53 VMT(s), e.g. materials/tile/house_floor01.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |
| MINOR | Cubemaps are packed under the pre-port map name | pak has materials/maps/ze_best_korea_css2; the engine looks up default cubemaps under materials/maps/ze_best_korea_css2_tf2/ | [NEEDS-INGAME] | Brushes keep their patched cubemaps; props/models fall back to the default cubemap. Porter: re-path or rebuild cubemaps (buildcubemaps). |
| MINOR | Packed particle manifest has the pre-port map name | maps/ze_best_korea_css2_particles.txt (engine loads maps/ze_best_korea_css2_tf2_particles.txt) | [STATIC-VERIFIED] | Porter: rename on pack. |

Checked:

- Lighting: LDR 6323008 B, HDR 6323008 B, 24 cubemaps, 0 overlays; checked 361 materials, 29 models, 174 static props, 201 sound refs, 2 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 14 trigger_hurt deal 500–2000/s (e.g. trigger_hurt 'babyrush_hurter' hammerid 4259); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 1 (none set): TF2 hull 48x82 (duck 62) scaled → ≈48 wide, 82.0 tall, 62.0 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: materials/additional_textures/swimming_buoys_net_ladder.vmt; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = default 1.
- 15 trigger_push (max speed 1250); 2 at ≥1000 u/s.
- 29 trigger_hurt; 11 deal ≥10000.
- 74 doors/movers/trains (max speed 1000).

Unresolved:

- Gaps between 32 and 48 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Outputs target entities missing in the CS:S original too | 2 target(s): 'i_mine_sound' ← func_physbox 'i_mine_phys' hammerid 109744 OnUser1.FireUser1; 'patron*' ← logic_relay 'MapManagerRoundEnd' hammerid 739519 OnTrigger.Kill | [STATIC-VERIFIED] | Pre-existing map bugs, same behaviour as CS:S; ignore unless a stage breaks. |

Checked:

- Entity lump: 1189 entities, ≈1047 networked (edict-using, heuristic); plugin adds ≈12 button + 18 breakable glow sprites + 0 item orbs; +448 for 64 players ⇒ ≈1525 of 2048 edicts. BSP 172 MB, pakfile 1337 files / 162 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

No findings.

Checked:

- Round time: roundtime_new 6000 (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: 6 start-disabled trigger_hurt ≥5000 (nuke → world-wipe win, addons/sourcemod/scripting/rlze_core.sp:161); 9 stage-clear say message(s) → stage auto-win
- Setup time: sm_rlze_setup_time = default 9.

## H. Plugin-side

No findings.

Checked:

- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
