# sky-sim-eu

EU rebrand of [TUDelft-CNS-ATM/bluesky](https://github.com/TUDelft-CNS-ATM/bluesky),
forked 2026-12-23.

## Licence

BlueSky is MIT. The copyright notice and the permission notice are kept in
`LICENSE`. MIT allows a rebrand with the notice kept.

## What this fork adds

`eu/verify.py` holds air traffic separation checks: great circle distance in
nautical miles, vertical separation in feet, a conflict test against the usual
5 NM / 1000 ft rule, and closing speed between two aircraft.

```bash
python3 eu/verify.py
```

Result on 2026-12-23: 5 tests, all pass.

## Upstream

All credit for the simulator goes to the TU Delft CNS/ATM group and the BlueSky
contributors.
