# 壊した版の検査結果

check.sh が書き出す（手で直さない）。Rattle の commit は `3237c1496bb7566637d2bacf51c67d8c984d4e56`。

## driver_claims_all

source: `3b9b50af00da588b`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 361 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## driver_confuses_again

source: `f5fb04dd9cc2315d`

```
error: `perform` has goals that its tactic doesn't prove
goal returns-then-is_read, line 352 : perform-io-ensures-as-written { } io.old read.io (at_return this-call) args.descriptor args.errand match-read.value
```

## driver_cuts_early

source: `8fd4d4797f2e6a91`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 280 : ⟦result ≡ specs.is_late limit since now⟧ where limit = args.limit, since = args.since, now = args.now, result = after-if-now-since.valu
```

## driver_forgets_taking

source: `b632214c584f8923`

```
error: `impl-Driver-R-take-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 194 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Asked in-Asked.field-0; tol
```

## driver_hides_failure

source: `cd84320778c63ca8`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 361 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## driver_hides_late

source: `49304e802dc53e2d`

```
error: as printed, the two types differ only where one has `false` (expected), right after `… ; talk = answered record {bytes = replicate {A = ℕ} 64 0; count = 
error: as printed, the two sides first differ where one has `true` (left), right after `… record {bytes = replicate {A = ℕ} 64 0; count = 0; is_late =`, and the
```

## driver_keeps_answer

source: `92a3e16a1dfd3fd1`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 170 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Done in-Done.field-0; told 
```

## driver_loses_errand

source: `6e28b04c2dc81972`

```
error: computed as far as they go, the two values differ only where one has `wait_in (known.at-invariant_of-self.before.before.before.before).at-perform-answer-
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal invariant_of-self, line 250 : Driver-invariant-Driver-as-written generics.R.Value { R-Rule = generics.R-Rule; } fields_of-self.mailbox fields_of-self.done 
```

## driver_makes_up

source: `9db42c9eed7f2b0b`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal returns-else-phase, line 178 : ⟦key : (state.new.told.name ≡ state.old.told.name) × (state.new.done ≡ state.old.done); name : told.new.name ≡ told.old.name
```

## driver_never_late

source: `1187421612696a1b`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 280 : ⟦result ≡ specs.is_late limit since now⟧ where limit = args.limit, since = args.since, now = args.now, result = false
```

## driver_restarts_clock

source: `e98e35411579f157`

```
error: computed as far as they go, the two values differ only where one has `known.match-since.since` (found) and the other has `known.args.now` (required)
```

## driver_twice

source: `6e4af9ae80850aaf`

```
error: expected type `known.io.old ++ call ∷ [] ≡ now`, but this has type `known.perform.io ++ call ∷ [] ≡ now`
error: as printed, the two types differ only where one has `known.io.old` (expected), at the start, and the other has `known.perform.io` (found)
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal perform-always, line 240 : AtEveryEvent (λ now. perform-io-always-as-written { } io.old now this-call args.descriptor in-Some.field-0) (λ now. impl-Driver-
```

## driver_wrong_bytes

source: `5880d5c0d50074ba`

```
error: `perform` has goals that its tactic doesn't prove
goal write-always, line 359 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call args.descriptor split_at-wanted.result.0) (λ now. perf
goal returns, line 362 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## echo_closes_waiting

source: `32ddd2bc405771dc`

```
error: record `needs.impl-Running-F-advance-known-17` has no field `work`
error: this tuple has 3 components but its type has 5 (`×` is flat: `(a , b , c)` is one triple)
```

## echo_greedy

source: `d8adb06e7ffa66ca`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: `impl-Running-F-advance` has goals that its tactic doesn't prove
goal returns, line 97 : impl-Running-F-advance-io-ensures-as-written generics.F.Value generics.F-Future generics.F-Drop { } io.old loop-used.io (at_return this-
```

## echo_greets

source: `f6011a4b50a90cf4`

```
error: record `needs.echo-known-2` has no field `loop-start` — the fields that can be named here are `this-call`, `args`, `requires`, `target`, `target-width`, 
error: `echo` has goals that its tactic doesn't prove
goal loop-answer-init, line 47 : echo.loop-answer { this-call = this-call; args = args; stream = borrow-write.new; stream-initial = borrow-write.new; target = t
goal write-2-requires-clause-allowed, line 56 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.writing bytes.now limit)⟧ where self = { old = loop-start.st
```

## echo_hangs_up

source: `7555a4377012a709`

```
error: `needs.echo-loop-answer-preserved-goal`: module `Rattle.echo_hangs_up.crate.needs` has no `echo-loop-answer-preserved-goal` that can be named from here (
error: `echo` has goals that its tactic doesn't prove
goal returns, line 61 : (echo-clauses args.stream).ensures loop-start.stream
```

## echo_hides_pause

source: `cdddc5e1742e0e6a`

```
error: as printed, the two types differ only where one has `false` (expected), right after `Taken known.args.now known.args.is_ready`, and the other has `known.
```

## echo_ignores_late

source: `af6c0425130d5a4e`

```
error: `is_over` has goals that its tactic doesn't prove
goal returns, line 108 : ⟦specs.IsOver result slot.now now⟧ where slot = args.slot, now = args.now, result = false
```

## echo_ignores_news

source: `3e84332453452ac0`

```
error: as printed, the two types differ only where one has `false` (expected), right after `get_or (set known.loop-index.ready way.number.result`, and the other
```

## echo_leaks

source: `6546fd4da6552464`

```
error: computed as far as they go, the two types differ only where one has `known.in-Some.field-0.descriptor` (expected) and the other has `0` (found)
```

## echo_other_connection

source: `cdc0e2bb9937ec9d`

```
error: as printed, the two types differ only where one has `OwnStep (Continuing EchoRule 1 known.args.now known.loop-used.driver known.loop-used.io) (a_step now
error: as printed, the two types first differ where one has `EchoRule` (expected), right after `Continues`, and the other has `(impl-Rule-for-Echo-members {𝓁}).
error: as printed, the two types differ only where one has `1` (expected), right after `Talks EchoRule`, and the other has `known.args.self.descriptor` (found)
```

## echo_reads_ahead

source: `997f1b7a47a52696`

```
error: expected type `known.borrow-read.new.id ≡ ?0 this_target known`, but this has type `known.loop-answer.stream.id ≡ known.args.stream.id`
error: `echo` has goals that its tactic doesn't prove
goal read-2-requires-clause-allowed, line 48 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.reading limit)⟧ where self = { old = borrow-read.new; new = b
goal loop-start-init, line 54 : echo.loop-start { this-call = this-call; args = args; stream = borrow-read-2.new; answer = await-answer.result; arrived = split_
```

## echo_repeats

source: `e4fcc42c4a74256b`

```
error: as printed, the two types differ only where one has `drop 0 known.split_at-arrived.result.0.now ≡ ?0 this_target known` (expected), right after `known.lo
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `0` (expected), right after `known.loop-start.stream.talk.sent ++ take known.await-count.result.coun
```

## echo_skips

source: `0fb5a64c6a9855eb`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `(known.await-count.result.count + 1)` (expected), right after `… known.split_at-arrived.result.0.no
```

## echo_sleeps_anyway

source: `14c4ad7fcee1db67`

```
error: `is_any` has goals that its tactic doesn't prove
goal returns-then-paused, line 237 : ⟦specs.IsAny result paused.now⟧ where paused = args.paused, result = false
```

## echo_waits_long

source: `28351564b6140a34`

```
error: computed as far as they go, the two types are `Path ℕ 3600 10` (expected) and `Path ℕ 3600 3600` (found): expected type `3600 ≡ time_limit`, but this has
```

## echo_wrong_mark

source: `062a01fd6cc3251b`

```
error: computed as far as they go, the two types first differ where one has `0` (expected) and the other has `known.loop-number.number` (found)
error: as printed, the two types first differ where one has `known.loop-number.number` (expected), right after `After (Welcomed known.in-Some.field-0 known.in-S
```

## echo_wrong_time

source: `d4b6f7e946692030`

```
error: as printed, the two types first differ where one has `After (Taking (option-Option-make-None {𝓁} ℕ) (state_of known.element-slots.value)) known.loop-numb
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `After (Taken`, and the other has `(option-Option
```

## pieces_writes_thrice

source: `3012d848835f295a`

```
error: `twice` has goals that its tactic doesn't prove
goal write-3-requires-clause-allowed, line 36 : ⟦specs.fs.MayDo allows (file self.old).session (specs.fs.IsWrite (file self.old).descriptor bytes.now)⟧ where se
goal returns, line 36 : (twice-clauses generics.T.Value generics.T-Logged args.file args.one args.two).ensures { }
```
