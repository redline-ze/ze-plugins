# ze_mario_tower_v4_tf2 — playtest checklist

Only what the static audit cannot prove. Tick in game.

- [ ] Ride the 1 fast trigger_push(es) (e.g. trigger_push, speed 1400): landing spots are still reachable with TF2 movement.
- [ ] Full round: zombies get released after setup, humans can't be stuck in spawn, round ends with a win (not only on the timer).
- [ ] Ladders: climb up/down every ladder as a human and as a zombie (rlze_combat ladder movement).
- [ ] End of map: final escape/nuke kills zombies or triggers the BLU win; next round resets doors/items.

Confirm these flagged findings:

- [ ] MAJOR: No static human win path found — no BLU game_round_win output, no start-disabled nuke trigger_hurt, no stage-clear say message
