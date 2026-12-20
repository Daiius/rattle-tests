# 壊した版の検査結果

check.sh が書き出す（手で直さない）。

## bad_caller

source: `4a2c2a30cad8eb00`、Rattle: `3237c1496`

```
error: `main` has goals that its tactic doesn't prove
goal next_tick-wait-requires-clause-unnamed-1, line 57 : ⟦now_millis + 2 * max tick_millis 1 < 2 ^ 128⟧ where now_millis = 3402823669209384634633746074317682114
```

## false_claim

source: `ec0400df0f503c77`、Rattle: `3237c1496`

```
error: `next_tick` has goals that its tactic doesn't prove
goal returns-clause-bounded, line 52 : ⟦result.1 ≤ now_millis + max tick_millis 1⟧ where now_millis = args.now_millis, tick_millis = args.tick_millis, result = 
```

## no_clock_back

source: `ce738df1934ce8cb`、Rattle: `3237c1496`

```
error: `next_tick` has goals that its tactic doesn't prove
goal overflow_add-timing_millis, line 45 : (if-on_schedule.timing_millis + max-tick_millis.result) < (2 ^ 128)
goal returns-clause-exact, line 51 : ⟦specs.nanos result.0 ≡ (result.1 - now_millis) * 10 ^ 6⟧ where now_millis = args.now_millis, result = (from_millis.result,
goal returns-clause-bounded, line 51 : ⟦result.1 ≤ now_millis + 2 * max tick_millis 1⟧ where now_millis = args.now_millis, tick_millis = args.tick_millis, resul
goal returns-clause-long_only_to_avoid, line 51 : ⟦(result.1 ≤ now_millis + max tick_millis 1) ⊎ (last_millis ≡ Some (result.1 - max tick_millis 1))⟧ where now_
```

## off_by_one

source: `6a937ec4e22a8a52`、Rattle: `3237c1496`

```
error: `next_tick` has goals that its tactic doesn't prove
goal returns-clause-later, line 52 : ⟦now_millis < result.1⟧ where now_millis = args.now_millis, result = (from_millis.result, if-eq.timing_millis)
```

## repeats

source: `f8b0ac5122de934b`、Rattle: `3237c1496`

```
error: `next_tick` has goals that its tactic doesn't prove
goal returns-clause-no_repeat, line 52 : ⟦last_millis ≢ Some result.1⟧ where last_millis = args.last_millis, result = (from_millis.result, if.timing_millis)
```

## step2

source: `1c239f1341608d8c`、Rattle: `3237c1496`

```
error: `next_boundary_after` has goals that its tactic doesn't prove
goal overflow_add-result, line 8 : ((args.now_millis - (args.now_millis % max-tick_millis.result)) + max-tick_millis.result) < (2 ^ 128)
error: `next_tick` has goals that its tactic doesn't prove
goal overflow_add-timing_millis, line 27 : (if-on_schedule.timing_millis + max-tick_millis.result) < (2 ^ 128)
goal overflow_sub-wait_millis, line 31 : args.now_millis ≤ if-eq.timing_millis
```
