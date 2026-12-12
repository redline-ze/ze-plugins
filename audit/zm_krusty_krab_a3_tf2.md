# zm_krusty_krab_a3_tf2 — static audit

Status: **WARN** · BLOCKER 0 · MAJOR 3 · MINOR 9

Source: `tf/maps/zm_krusty_krab_a3_tf2.bsp` on the VPS (66 MB, BSP v20). Read-only static analysis; tags: [STATIC-VERIFIED] = proven from files, [NEEDS-INGAME] = needs a playtest. This report never calls a map clean: see *Unresolved* under each check.

## A. Inventory

No findings.

Checked:

- Profile `addons/sourcemod/configs/redline_ze/maps/zm_krusty_krab_a3_tf2.cfg` parses; keys used: boss_breakables, boss_counters, ignore_buttons, stage_autowin, convars, items. All keys are read by the plugins (addons/sourcemod/scripting/rlze_mapbridge.sp:298-330, addons/sourcemod/scripting/rlze_items.sp:155-179).
- Original CS:S BSP: `zm_krusty_krab_a3.bsp` (46 MB).
- FastDL `maps/zm_krusty_krab_a3_tf2.bsp.bz2` unpacks byte-identical to the live BSP.

## B. Profile ↔ BSP

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Templated items not present when rlze_items looks for them | 1 item(s): the point_template removes the carrier at map spawn (spawnflag 1 not set) and no logic_auto re-spawns it with preserved names (spawnflag 2) before the round-start resolve: kitchengrenades (point_template 'Grenadespawner' hammerid 495951 sf 2; ForceSpawn from func_button hammerid 147019 OnPressed delay 0) | [STATIC-VERIFIED] | rlze_items resolves carriers by exact name once, 1 s after round start (addons/sourcemod/scripting/rlze_items.sp:808, 236-243); copies spawned later (or renamed &0001 without sf 2) are never tracked. Needs template support (see H). |

Checked:

- Every name in the profile exists in this BSP (validate_profiles.py --maps-dir on the VPS: 26 profiles, 0 errors).
- func_button hammerid 510759 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button hammerid 520408 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- func_button hammerid 520477 is damage-activated only: TF2 damage presses it natively; mapbridge does not aim-press it (addons/sourcemod/scripting/rlze_mapbridge.sp:1149).
- 63 func_button/func_rot_button (59 unnamed), 0 start locked, 0 single-use (wait -1); ignore_buttons lists 0. human_only_buttons = -1 (falls back to sm_rlze_zombie_buttons, default 1: zombies can press).
- stage_autowin is on (profile) but no server `say` in the map matches the stage-clear regex (addons/sourcemod/scripting/rlze_mapbridge.sp:118): the fallback never arms.
- CS:S original had 4 named weapon_* item(s); profile has 4 item(s).

Unresolved:

- Zombie access to stage buttons: CS:S zombies could +use buttons too, so this is parity, but which buttons zombies can exploit needs a playtest (no per-button team filter data in the BSP).

## C. CS:S leftovers, teams, commands

No findings.

Checked:

- Spawns: 32 BLU (humans), 32 RED (zombies), 0 any-team.
- CS:S original: 32 CT, 32 T spawns.
- point_servercommand verbs: say x2 (all checked against the porter allowlist).

## D. Textures, models, sounds, lighting

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/custom: white.vtf; referenced by materials/custom/white.vmt [$basetexture] — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VTF |
| MAJOR | Missing texture ($basetexture) | 1 file(s) in materials/models/props_industrial: warehouse_shelves.vtf; referenced by materials/models/props_industrial/warehouse_shelves.vmt [$basetexture] (model models/props_industrial/warehouse_shelf001.mdl) — all present in the CS:S VPK but not packed (porter) | [STATIC-VERIFIED] | Pack the VTF from the CS:S VPK |
| MINOR | Missing material (purple/black checker) (tool texture, faces are compiled as nodraw) | 1 file(s) in materials/tf2m/materials/tools: toolsnodraw.vmt; referenced by world surface (texdata) — not in TF2, the pakfile or the CS:S VPK (custom content) | [STATIC-VERIFIED] | Pack the VMT and its VTFs |
| MINOR | Collision model (.phy) missing | 3 file(s) in models/firewavezzmodels: metaldoor1.phy, metalwindow1.phy, metalwindow2.phy; referenced by prop_dynamic#227, prop_dynamic#228, prop_dynamic#394 (+3 more) (+1 more) — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/cs_italy: winerack_small.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/de_dust: du_antenna_b.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Collision model (.phy) missing | 1 file(s) in models/props/de_train: handrail_singlespan_128.phy; referenced by prop_static — CS:S has no .phy either (same as the original) | [NEEDS-INGAME] | Pack the .phy |
| MINOR | Packed world materials without $surfaceprop | 15 VMT(s), e.g. materials/spongebob/krusty_krab/rope.vmt | [STATIC-VERIFIED] | Cosmetic (default footsteps/impacts); add $surfaceprop if it matters. |

Checked:

- Lighting: LDR 5270300 B, HDR 0 B, 0 cubemaps, 28 overlays; checked 122 materials, 97 models, 314 static props, 78 sound refs, 0 particle systems.

Unresolved:

- Model skins switched at runtime (Skin input / AddOutput skin) are not checked: only the skins props and entities set in the BSP.

## E. Gameplay geometry

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | trigger_hurt damage tuned for 100 HP CS:S players | 2 trigger_hurt deal 999–999/s (e.g. trigger_hurt 'hurt_little_room' hammerid 489978); instant kill in CS:S, but zombies have 9000 HP and Heavies 300 | [NEEDS-INGAME] | Playtest lasers/kill zones; raise damage in an entity patch where a zombie should die. |

Checked:

- Player scale 0.75 (profile sm_rlze_player_scale): TF2 hull 48x82 (duck 62) scaled → ≈36 wide, 61.5 tall, 46.5 ducked, vs CS:S 32x72 (duck 54). Whether TF2 scales the collision hull with SetModelScale is runtime behaviour (needs a test).
- 0 func_ladder entities (VBSP merges CS:S ladders into world brushes, so 0 does not mean no ladders), ladder textures in texdata: none; ladders are climbed through CONTENTS_LADDER traces on world brushes (addons/sourcemod/scripting/rlze_combat.sp:1232, 1302) and func_brush named like sm_rlze_ladder_brush_name (addons/sourcemod/scripting/rlze_combat.sp:284); sm_rlze_ladders = 1.
- 9 trigger_push (max speed 500); 0 at ≥1000 u/s.
- 4 trigger_hurt; 0 deal ≥10000.
- 22 doors/movers/trains (max speed 100).

Unresolved:

- Gaps between 32 and 36 units wide pass a CS:S player but not a TF2 one; finding them needs collision-geometry analysis that this audit does not do.
- Vents, crawlspaces, low ceilings and player-clip gaps: not computed (needs brush/clip geometry).

## F. Engine limits and I/O integrity

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | Outputs target entities missing in the CS:S original too | 3 target(s): 'secret_happy_nade_rotating1' ← logic_relay 'Secret_nade_rlze_pickup' OnTrigger.StartForward; 'secret_happy_nade_trail1' ← logic_relay 'Secret_nade_rlze_pickup' OnTrigger.TurnOn; 'secret_happy_nade_trail_timer1' ← logic_relay 'Secret_nade_rlze_pickup' OnTrigger.Enable | [STATIC-VERIFIED] | Pre-existing map bugs, same behaviour as CS:S; ignore unless a stage breaks. |

Checked:

- Entity lump: 828 entities, ≈816 networked (edict-using, heuristic); plugin adds ≈63 button + 11 breakable glow sprites + 4 item orbs; +448 for 64 players ⇒ ≈1342 of 2048 edicts. BSP 66 MB, pakfile 809 files / 52 MB.

Unresolved:

- Inputs that no entity accepts: not checked (needs per-class input tables).

## G. Round flow

No findings.

Checked:

- Round time: map sends no roundtime_new: sm_rlze_default_roundtime (900 s) applies (addons/sourcemod/scripting/rlze_mapbridge.sp:141).
- Human win paths: ZM mode: survivors win when the round timer runs out (addons/sourcemod/scripting/rlze_core.sp:1722)
- Setup time: sm_rlze_setup_time = 20.

## H. Plugin-side

| Sev | Finding | Evidence | Tag | Suggested fix |
|---|---|---|---|---|
| MINOR | 'Use Opens' doors rely on +use | 7 func_door/func_door_rotating with spawnflag 256, e.g. func_door_rotating 'Door01' hammerid 1341, func_door_rotating 'Frontdoor_krab' hammerid 128088, func_door_rotating 'Frontdoor_krab' hammerid 128109, func_door_rotating 'Door03' hammerid 133067 | [NEEDS-INGAME] | Only +use opens them (mapbridge forces tf_allow_player_use 1, addons/sourcemod/scripting/rlze_mapbridge.sp:536); confirm E opens them. |

Checked:

- Proposal: template-aware items in rlze_items (hook point_template OnEntitySpawned and resolve the carrier by name prefix) — 1 item(s) here depend on it.
- Proposal: profile key `hurt_scale` (multiply trigger_hurt damage between 100 and 9000 on spawn) instead of per-map entity patches.
- No team_round_timer in the BSP: rlze_core creates one (addons/sourcemod/scripting/rlze_core.sp:1673-1695).
- No cubemaps compiled.
