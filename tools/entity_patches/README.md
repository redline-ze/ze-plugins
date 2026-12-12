# Entity patches

Small, reviewed fixes to a map's entity lump, applied with `tools/bsp_entity_patch.py`.
Only the entity lump changes, so players don't have to re-download the map (the engine's map
check skips that lump) and the FastDL `.bz2` can stay as it is.

| Map | Fix |
| --- | --- |
| `ze_infected_tramway_v3_3_tf2` | Stops the "Reseting game" nuke that looped every round. Every round plays Easy. |
| `ze_ffvii_mako_reactor_v5_3_tf2` | Beating Normal no longer moves the map to Hard; the win message no longer says so. |

Why these maps broke: CS:S keeps `func_brush` entities (and their on/off state) across rounds,
TF2 does not. Maps that store "which difficulty is next" in `func_brush` state therefore start
from their first-round defaults every round in TF2.

## Applying on the server (map not running)

```
cd ~/redline-ze            # a checkout of this repo
M=ze_infected_tramway_v3_3_tf2
python3 -I tools/bsp_entity_patch.py ~/tf2server/tf/maps/$M.bsp tools/entity_patches/$M.json --check
python3 -I tools/bsp_entity_patch.py ~/tf2server/tf/maps/$M.bsp tools/entity_patches/$M.json -o /tmp/$M.bsp
cp ~/tf2server/tf/maps/$M.bsp ~/rlze_map_backups/$M.bsp.orig   # keep the original
mv /tmp/$M.bsp ~/tf2server/tf/maps/$M.bsp
```

The tool refuses to run twice on the same map (the outputs it removes are gone), so a re-run
after the swap fails safely.
