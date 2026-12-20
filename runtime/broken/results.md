# 壊した版の検査結果

check.sh が書き出す（手で直さない）。Rattle の commit は `3237c1496bb7566637d2bacf51c67d8c984d4e56`。

## driver_claims_all

source: `7b3128f8f5b9061a`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 319 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## driver_confuses_again

source: `56e760d3811904b1`

```
error: `perform` has goals that its tactic doesn't prove
goal returns-then-is_read, line 310 : perform-io-ensures-as-written { } io.old read.io (at_return this-call) args.descriptor args.errand match-read.value
```

## driver_forgets_taking

source: `be0d3b6fcdfc76ba`

```
error: `impl-Driver-R-take-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 190 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Asked in-Asked.field-0; tol
```

## driver_hides_failure

source: `a22d5170bfbfba60`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 319 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## driver_keeps_answer

source: `bb74d3345c2005b5`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 166 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Done in-Done.field-0; told 
```

## driver_loses_errand

source: `91026bb8e1fe63d0`

```
error: as printed, the two types differ only where one has `known.args.self.old.id` (expected), right after `known.args.self.new.id ≡`
error: as printed, the two types differ only where one has `(Driver-make-Driver {𝓁} generics.R.Value known.fields_of-self.mailbox known.fields_of-self.done (opt
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal invariant_of-self, line 235 : Driver-invariant-Driver-as-written generics.R.Value { R-Rule = generics.R-Rule; } fields_of-self.mailbox fields_of-self.done 
```

## driver_makes_up

source: `216302f83e39d125`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal returns-else-phase, line 174 : ⟦key : (state.new.told.name ≡ state.old.told.name) × (state.new.done ≡ state.old.done); name : told.new.name ≡ told.old.name
```

## driver_twice

source: `98b7227ba3789976`

```
error: expected type `known.io.old ++ call ∷ [] ≡ now`, but this has type `known.perform.io ++ call ∷ [] ≡ now`
error: as printed, the two types differ only where one has `known.io.old` (expected), at the start, and the other has `known.perform.io` (found)
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal perform-always, line 233 : AtEveryEvent (λ now. perform-io-always-as-written { } io.old now this-call args.descriptor in-Some.field-0) (λ now. impl-Driver-
```

## driver_wrong_bytes

source: `3a9adfe0c988f14b`

```
error: `perform` has goals that its tactic doesn't prove
goal write-always, line 317 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call args.descriptor split_at-wanted.result.0) (λ now. perf
goal returns, line 320 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## echo_closes_waiting

source: `44925fcde12e3420`

```
error: record `needs.impl-Running-F-advance-known-17` has no field `work`
error: this tuple has 3 components but its type has 4 (`×` is flat: `(a , b , c)` is one triple)
```

## echo_greedy

source: `401893a436add3f3`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: `impl-Running-F-advance` has goals that its tactic doesn't prove
goal returns, line 93 : impl-Running-F-advance-io-ensures-as-written generics.F.Value generics.F-Future generics.F-Drop { } io.old loop-used.io (at_return this-
```

## echo_greets

source: `db24765bb5bb6137`

```
error: record `needs.echo-known-2` has no field `loop-start` — the fields that can be named here are `this-call`, `args`, `requires`, `target`, `target-width`, 
error: `echo` has goals that its tactic doesn't prove
goal loop-answer-init, line 43 : echo.loop-answer { this-call = this-call; args = args; stream = borrow-write.new; stream-initial = borrow-write.new; target = t
goal write-2-requires-clause-allowed, line 52 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.writing bytes.now)⟧ where self = { old = loop-start.stream; 
```

## echo_hangs_up

source: `427d630366598876`

```
error: `needs.echo-loop-answer-preserved-goal`: module `Rattle.echo_hangs_up.crate.needs` has no `echo-loop-answer-preserved-goal` that can be named from here (
error: `echo` has goals that its tactic doesn't prove
goal returns, line 57 : (echo-clauses args.stream).ensures loop-start.stream
```

## echo_hides_pause

source: `be93c9201319053b`

```
error: as printed, the two types differ only where one has `false` (expected), right after `Taken known.args.is_ready`, and the other has `known.advance-after.r
```

## echo_ignores_news

source: `6594704fe52203ed`

```
error: as printed, the two types differ only where one has `false` (expected), right after `get_or (set known.loop-index.ready way.number.result`, and the other
```

## echo_leaks

source: `17c0f474a756ad11`

```
error: computed as far as they go, the two types differ only where one has `known.in-Some.field-0.descriptor` (expected) and the other has `0` (found)
```

## echo_other_connection

source: `907cda1a05ec6710`

```
error: as printed, the two types differ only where one has `OwnStep (Continuing EchoRule 1 known.loop-used.driver.talk known.loop-used.io) (a_step now.before no
error: as printed, the two types first differ where one has `EchoRule` (expected), right after `Continues`, and the other has `(impl-Rule-for-Echo-members {𝓁}).
error: computed as far as they go, the two types differ only where one has `Talks (λ talk x. elim x as (λ x'. Type 0) [ nothing ↦ ⊥ | reading ↦ ◌≡◌ {A = List ℕ}
```

## echo_reads_ahead

source: `38569acec207b4e8`

```
error: expected type `known.borrow-read.new.id ≡ ?0 this_target known`, but this has type `known.loop-answer.stream.id ≡ known.args.stream.id`
error: `echo` has goals that its tactic doesn't prove
goal read-2-requires-clause-allowed, line 44 : ⟦R-Rule.allows (specs.settled self.old.talk) specs.reading⟧ where self = { old = borrow-read.new; new = borrow-re
goal loop-start-init, line 50 : echo.loop-start { this-call = this-call; args = args; stream = borrow-read-2.new; answer = await-answer.result; arrived = split_
```

## echo_repeats

source: `cd17a3ec2ca096e4`

```
error: as printed, the two types differ only where one has `drop 0 known.split_at-arrived.result.0.now ≡ ?0 this_target known` (expected), right after `known.lo
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `0` (expected), right after `known.loop-start.stream.talk.sent ++ take known.await-count.result (dro
```

## echo_skips

source: `1904be4d7f94cfc0`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `(known.await-count.result + 1)` (expected), right after `… known.split_at-arrived.result.0.now) ++ 
```

## echo_sleeps_anyway

source: `b7d0baa75ea7be90`

```
error: `is_any` has goals that its tactic doesn't prove
goal returns-then-paused, line 223 : ⟦specs.IsAny result paused.now⟧ where paused = args.paused, result = false
```

## echo_wrong_mark

source: `56af30e6f7a58def`

```
error: computed as far as they go, the two types first differ where one has `0` (expected) and the other has `known.loop-number.number` (found)
error: as printed, the two types first differ where one has `known.loop-number.number` (expected), right after `After (Welcomed known.in-Some.field-0 known.in-S
```

## pieces_writes_thrice

source: `3012d848835f295a`

```
error: `twice` has goals that its tactic doesn't prove
goal write-3-requires-clause-allowed, line 36 : ⟦specs.fs.MayDo allows (file self.old).session (specs.fs.IsWrite (file self.old).descriptor bytes.now)⟧ where se
goal returns, line 36 : (twice-clauses generics.T.Value generics.T-Logged args.file args.one args.two).ensures { }
```
