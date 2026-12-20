# 壊した版の検査結果

check.sh が書き出す（手で直さない）。Rattle の commit は `3237c1496bb7566637d2bacf51c67d8c984d4e56`。

## driver_claims_all

source: `4a4e681afbaafcac`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 363 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## driver_confuses_again

source: `5611d389894f4d21`

```
error: `perform` has goals that its tactic doesn't prove
goal returns-then-is_read, line 354 : perform-io-ensures-as-written { } io.old read.io (at_return this-call) args.descriptor args.errand match-read.value
```

## driver_cuts_early

source: `90e8cc849b9fc9a0`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 282 : ⟦result ≡ specs.is_late limit since now⟧ where limit = args.limit, since = args.since, now = args.now, result = after-if-now-since.valu
```

## driver_forgets_taking

source: `358aff85e1d344a9`

```
error: `impl-Driver-R-take-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 196 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Asked in-Asked.field-0; tol
```

## driver_hides_failure

source: `36dd1d7b953bc227`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 363 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## driver_hides_late

source: `b0f027d16837d6b0`

```
error: as printed, the two types differ only where one has `false` (expected), right after `… talk = answered record {bytes = replicate {A = ℕ} 512 0; count = 0
error: as printed, the two sides first differ where one has `true` (left), right after `… record {bytes = replicate {A = ℕ} 512 0; count = 0; is_late =`, and th
```

## driver_keeps_answer

source: `ce34f31334d6824b`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 172 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Done in-Done.field-0; told 
```

## driver_loses_errand

source: `0b5273afe164b748`

```
error: computed as far as they go, the two values differ only where one has `wait_in (known.at-invariant_of-self.before.before.before.before).at-perform-answer-
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal invariant_of-self, line 252 : Driver-invariant-Driver-as-written generics.R.Value { R-Rule = generics.R-Rule; } fields_of-self.mailbox fields_of-self.done 
```

## driver_makes_up

source: `d1bff10548bab320`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal returns-else-phase, line 180 : ⟦key : (state.new.told.name ≡ state.old.told.name) × (state.new.done ≡ state.old.done); name : told.new.name ≡ told.old.name
```

## driver_never_late

source: `0616647029ecc6e9`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 282 : ⟦result ≡ specs.is_late limit since now⟧ where limit = args.limit, since = args.since, now = args.now, result = false
```

## driver_restarts_clock

source: `176332d4e97408d7`

```
error: computed as far as they go, the two values differ only where one has `known.match-since.since` (found) and the other has `known.args.now` (required)
```

## driver_twice

source: `33046c0ae1083978`

```
error: expected type `known.io.old ++ call ∷ [] ≡ now`, but this has type `known.perform.io ++ call ∷ [] ≡ now`
error: as printed, the two types differ only where one has `known.io.old` (expected), at the start, and the other has `known.perform.io` (found)
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal perform-always, line 242 : AtEveryEvent (λ now. perform-io-always-as-written { } io.old now this-call args.descriptor in-Some.field-0) (λ now. impl-Driver-
```

## driver_wrong_bytes

source: `0a98aabfdf73c315`

```
error: `perform` has goals that its tactic doesn't prove
goal write-always, line 361 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call args.descriptor split_at-wanted.result.0) (λ now. perf
goal returns, line 364 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## echo_greets

source: `85df4b8b8cbe8606`

```
error: record `needs.echo-known-2` has no field `loop-start` — the fields that can be named here are `this-call`, `args`, `requires`, `target`, `target-width`, 
error: `echo` has goals that its tactic doesn't prove
goal loop-answer-init, line 36 : echo.loop-answer { this-call = this-call; args = args; stream = borrow-write.new; stream-initial = borrow-write.new; target = t
goal write-2-requires-clause-allowed, line 45 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.writing bytes.now limit)⟧ where self = { old = loop-start.st
```

## echo_hangs_up

source: `8df14958e1d592b0`

```
error: `needs.echo-loop-answer-preserved-goal`: module `Rattle.echo_hangs_up.crate.needs` has no `echo-loop-answer-preserved-goal` that can be named from here (
error: `echo` has goals that its tactic doesn't prove
goal returns, line 50 : (echo-clauses args.stream).ensures loop-start.stream
```

## echo_reads_ahead

source: `a115bd6f912473a9`

```
error: expected type `known.borrow-read.new.id ≡ ?0 this_target known`, but this has type `known.loop-answer.stream.id ≡ known.args.stream.id`
error: `echo` has goals that its tactic doesn't prove
goal read-2-requires-clause-allowed, line 37 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.reading limit)⟧ where self = { old = borrow-read.new; new = b
goal loop-start-init, line 43 : echo.loop-start { this-call = this-call; args = args; stream = borrow-read-2.new; answer = await-answer.result; arrived = split_
```

## echo_repeats

source: `388d29c100945b3c`

```
error: as printed, the two types differ only where one has `drop 0 known.split_at-arrived.result.0.now ≡ ?0 this_target known` (expected), right after `known.lo
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `0` (expected), right after `known.loop-start.stream.talk.sent ++ take known.await-count.result.coun
```

## echo_skips

source: `222028542f3a0d88`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `(known.await-count.result.count + 1)` (expected), right after `… known.split_at-arrived.result.0.no
```

## echo_waits_long

source: `cf4859731d9351be`

```
error: computed as far as they go, the two types are `Path ℕ 3600 10` (expected) and `Path ℕ 3600 3600` (found): expected type `3600 ≡ time_limit`, but this has
```

## pieces_writes_thrice

source: `3012d848835f295a`

```
error: `twice` has goals that its tactic doesn't prove
goal write-3-requires-clause-allowed, line 36 : ⟦specs.fs.MayDo allows (file self.old).session (specs.fs.IsWrite (file self.old).descriptor bytes.now)⟧ where se
goal returns, line 36 : (twice-clauses generics.T.Value generics.T-Logged args.file args.one args.two).ensures { }
```

## server_closes_waiting

source: `f2cfe29631951269`

```
error: record `needs.impl-Running-R-F-advance-known-17` has no field `work`
error: this tuple has 3 components but its type has 5 (`×` is flat: `(a , b , c)` is one triple)
```

## server_greedy

source: `f6e5df7a4ac6dedb`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: `impl-Running-R-F-advance` has goals that its tactic doesn't prove
goal returns, line 59 : impl-Running-R-F-advance-io-ensures-as-written generics.R.Value generics.F.Value generics.R-Rule generics.R-Drop generics.F-Future gener
```

## server_hides_pause

source: `6a16808881a19ea5`

```
error: as printed, the two types differ only where one has `false` (expected), right after `… generics.R-Rule.allows generics.R-Rule.ends) known.args.now known.
```

## server_ignores_late

source: `9e1515c4816dc1d4`

```
error: `is_over` has goals that its tactic doesn't prove
goal returns, line 70 : ⟦specs.IsOver result slot.now now⟧ where slot = args.slot, now = args.now, result = false
```

## server_ignores_news

source: `af7d72bf160d101e`

```
error: as printed, the two types differ only where one has `false` (expected), right after `get_or (set known.loop-index.ready way.number.result`, and the other
```

## server_leaks

source: `446398dc78b5f04b`

```
error: as printed, the two sides first differ where one has `known.in-Some.field-0.descriptor` (left), right after `Advanced (rule_of generics.R-Rule.allows gen
error: expected type `Visit (rule_of generics.R-Rule.allows generics.R-Rule.ends) listener epoll number 0 (settled known.in-Some.field-0.driver.talk) known.in-S
error: expected type `Taken (rule_of generics.R-Rule.allows generics.R-Rule.ends) known.args.now known.args.is_ready known.advance-after.result.1 (Some (known.i
```

## server_other_connection

source: `37e4812ed13895a3`

```
error: as printed, the two types differ only where one has `OwnStep (Continuing generics.R-Rule.allows 1 known.args.now known.loop-used.driver known.loop-used.i
error: as printed, the two types differ only where one has `known.args.self.descriptor` (expected), right after `Continues generics.R-Rule.allows`, and the othe
error: as printed, the two types differ only where one has `1` (expected), right after `Talks generics.R-Rule.allows`, and the other has `known.args.self.descri
```

## server_sleeps_anyway

source: `3e90ab96fec433db`

```
error: `is_any` has goals that its tactic doesn't prove
goal returns-then-paused, line 212 : ⟦specs.IsAny result paused.now⟧ where paused = args.paused, result = false
```

## server_wrong_mark

source: `e8c27113e1d714a5`

```
error: as printed, the two types first differ where one has `After (Greeting (rule_of generics.R-Rule.allows generics.R-Rule.ends) known.in-Some.field-0 known.i
error: as printed, the two types first differ where one has `known.loop-number.number` (expected), right after `… generics.R-Rule.ends) known.in-Some.field-0 kn
```

## server_wrong_time

source: `313fbaa5a4e5d9ce`

```
error: as printed, the two types first differ where one has `After (Taking (rule_of generics.R-Rule.allows generics.R-Rule.ends) (option-Option-make-None {𝓁} ℕ)
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `After (Taken (rule_of generics.R-Rule.allows gen
```

## web_hangs_up

source: `e2d450b860f27065`

```
error: `needs.converse-returns-then-not-stays-goal`: module `Rattle.web_hangs_up.crate.needs` has no `converse-returns-then-not-stays-goal` that can be named fr
error: record `needs.converse-known-18` has no field `if-not-stays`
error: `converse` has goals that its tactic doesn't prove
goal returns-then-stays, line 67 : (converse-clauses args.stream).ensures borrow-send.new
```

## web_ignores_rest

source: `cad3dc6601b41bd1`

```
error: computed as far as they go, the two types differ only where one has `way.split_at-request` (expected) and the other has `way.split_at` (found), in 15 pla
```

## web_impatient

source: `ef022e5f11e16b14`

```
error: record `needs.receive-known-6` has no field `if-size-lt4096`
error: record `needs.receive-known-19` has no field `if-size-lt4096`
error: `receive` has goals that its tactic doesn't prove
goal returns, line 89 : (receive-clauses args.stream args.place).ensures (Received-make-Whole loop-size.size)
```

## web_keeps_talking

source: `a8405c0d92539d92`

```
error: as printed, the two types differ only where one has `way.persists-stays.result` (expected), right after `known.match.value.now ≡ respond`, and the other 
```

## web_misplaces

source: `9722338692ba531e`

```
error: expected type `known.split_at-then-not-is_ready.result.0.now ≡ ?2 this_target known`
```

## web_pretends_whole

source: `ab180aad5b4b5c5c`

```
error: computed as far as they go, the two types are `known.loop-size.size ≤ 4608 × Path (List ℕ) known.args.stream.new.talk.received (known.args.str…[1250 byte
```

## web_repeats_response

source: `a61f29f43fd37e0f`

```
error: as printed, the two types first differ where one has `known.borrow-receive.new.talk` (expected), right after `Sent known.await-is_sent.result`, and the o
error: `converse` has goals that its tactic doesn't prove
goal send-2-requires-clause-allowed, line 66 : ⟦specs.MayAnswer stream.old.talk response.now⟧ where stream = { old = borrow-send.new; new = borrow-send-2.new; }
```

## web_skips

source: `18b9bfc660a55b7f`

```
error: as printed, the two types first differ where one has `known.await-count.result.count` (expected), right after `take (known.loop-start.start +`, and the o
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## web_waits_long

source: `381168a98418727e`

```
error: computed as far as they go, the two types are `Path ℕ 3600 10` (expected) and `Path ℕ 3600 3600` (found): expected type `3600 ≡ time_limit`, but this has
```

## web_wrong_request

source: `932a142a5fa14691`

```
error: as printed, the two types differ only where one has `way.split_at-request.result.0.now` (expected), right after `known.match.value.now ≡ respond way.pers
```
