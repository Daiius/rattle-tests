# 壊した版の検査結果

check.sh が書き出す（手で直さない）。Rattle の commit は `3237c1496bb7566637d2bacf51c67d8c984d4e56`。

## driver_carries_over

source: `d3948f8ddb80e52d`

```
error: `begin` has goals that its tactic doesn't prove
goal returns, line 294 : ⟦result ≡ specs.first (specs.last_of last) (specs.order_of errand) now⟧ where last = args.last, errand = args.errand, now = args.now, r
```

## driver_claims_all

source: `7ad8310f2beee2af`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 392 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## driver_confuses_again

source: `906ae0027b1c75f7`

```
error: `perform` has goals that its tactic doesn't prove
goal returns-then-is_read, line 383 : perform-io-ensures-as-written { } io.old read.io (at_return this-call) args.descriptor args.errand match-read.value
```

## driver_cuts_early

source: `2b7ec70c1cf90688`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 311 : ⟦result ≡ specs.is_late (specs.seconds_of limit) since now⟧ where limit = args.limit, since = args.since, now = args.now, result = afte
```

## driver_forgets_start

source: `799182d50e680a32`

```
error: `begin` has goals that its tactic doesn't prove
goal returns, line 294 : ⟦result ≡ specs.first (specs.last_of last) (specs.order_of errand) now⟧ where last = args.last, errand = args.errand, now = args.now, r
```

## driver_forgets_taking

source: `153e46e70bdadcb0`

```
error: `impl-Driver-R-take-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 207 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Asked in-Asked.field-0; tol
```

## driver_hides_failure

source: `251d735def0d84ca`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 392 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## driver_hides_late

source: `0b620920ee47d056`

```
error: computed as far as they go, the two values differ only where one has `true` (found) and the other has `false` (required)
```

## driver_keeps_answer

source: `e1791752ac52d1ff`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 183 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Done in-Done.field-0; told 
```

## driver_loses_errand

source: `eeaf8e4b93c01bf1`

```
error: computed as far as they go, the two values differ only where one has `wait_in ((known.at-invariant_of-self.before.before.before).at-perform-answer-requir
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal invariant_of-self, line 264 : Driver-invariant-Driver-as-written generics.R.Value { R-Rule = generics.R-Rule; } fields_of-self.mailbox fields_of-self.done 
```

## driver_makes_up

source: `e4e8f48115ab8261`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal returns-else-phase, line 191 : ⟦key : (state.new.told.name ≡ state.old.told.name) × (state.new.done ≡ state.old.done); name : told.new.name ≡ told.old.name
```

## driver_never_late

source: `0c77d5ca9c72491a`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 311 : ⟦result ≡ specs.is_late (specs.seconds_of limit) since now⟧ where limit = args.limit, since = args.since, now = args.now, result = fals
```

## driver_restarts_clock

source: `1c1d69d5f8c7bd89`

```
error: computed as far as they go, the two values differ only where one has `known.match-since.since` (found) and the other has `known.args.now` (required)
```

## driver_twice

source: `315646767b899d23`

```
error: expected type `known.io.old ++ call ∷ [] ≡ now`, but this has type `known.perform.io ++ call ∷ [] ≡ now`
error: as printed, the two types differ only where one has `known.io.old` (expected), at the start, and the other has `known.perform.io` (found)
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal perform-always, line 258 : AtEveryEvent (λ now. perform-io-always-as-written { } io.old now this-call args.descriptor in-Some.field-0) (λ now. impl-Driver-
```

## driver_wrong_bytes

source: `4581e49a1c50cee4`

```
error: `perform` has goals that its tactic doesn't prove
goal write-always, line 390 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call args.descriptor split_at-wanted.result.0) (λ now. perf
goal returns, line 393 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## echo_greets

source: `d351622bc986cf7d`

```
error: record `needs.echo-known-2` has no field `loop-start` — the fields that can be named here are `this-call`, `args`, `requires`, `target`, `target-width`, 
error: `echo` has goals that its tactic doesn't prove
goal loop-answer-init, line 36 : echo.loop-answer { this-call = this-call; args = args; stream = borrow-write.new; stream-initial = borrow-write.new; target = t
goal write-2-requires-clause-allowed, line 45 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.writing bytes.now limit)⟧ where self = { old = loop-start.st
```

## echo_hangs_up

source: `a5fb5b6a4f75fdae`

```
error: `needs.echo-loop-answer-preserved-goal`: module `Rattle.echo_hangs_up.crate.needs` has no `echo-loop-answer-preserved-goal` that can be named from here (
error: `echo` has goals that its tactic doesn't prove
goal returns, line 50 : (echo-clauses args.stream).ensures loop-start.stream
```

## echo_reads_ahead

source: `40f484b5ce4657c4`

```
error: expected type `known.borrow-read.new.id ≡ ?0 this_target known`, but this has type `known.loop-answer.stream.id ≡ known.args.stream.id`
error: `echo` has goals that its tactic doesn't prove
goal read-2-requires-clause-allowed, line 37 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.reading limit)⟧ where self = { old = borrow-read.new; new = b
goal loop-start-init, line 43 : echo.loop-start { this-call = this-call; args = args; stream = borrow-read-2.new; answer = await-answer.result; arrived = split_
```

## echo_repeats

source: `b463450fd45e9967`

```
error: as printed, the two types differ only where one has `drop 0 known.split_at-arrived.result.0.now ≡ ?0 this_target known` (expected), right after `known.lo
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `0` (expected), right after `known.loop-start.stream.talk.sent ++ take known.await-count.result.coun
```

## echo_skips

source: `2731ae8692b34749`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `(known.await-count.result.count + 1)` (expected), right after `… known.split_at-arrived.result.0.no
```

## echo_waits_long

source: `1cc17b6c835c585a`

```
error: expected type `LIMIT-value {𝓁} ≡ time_limit`, but this has type `LIMIT-value {𝓁} ≡ LIMIT-value {𝓁}`
```

## pieces_writes_thrice

source: `3012d848835f295a`

```
error: `twice` has goals that its tactic doesn't prove
goal write-3-requires-clause-allowed, line 36 : ⟦specs.fs.MayDo allows (file self.old).session (specs.fs.IsWrite (file self.old).descriptor bytes.now)⟧ where se
goal returns, line 36 : (twice-clauses generics.T.Value generics.T-Logged args.file args.one args.two).ensures { }
```

## server_closes_waiting

source: `53569df8523bdd41`

```
error: record `needs.impl-Running-R-F-advance-known-17` has no field `work`
error: this tuple has 3 components but its type has 5 (`×` is flat: `(a , b , c)` is one triple)
```

## server_greedy

source: `c2884e94daae7c39`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: `impl-Running-R-F-advance` has goals that its tactic doesn't prove
goal returns, line 59 : impl-Running-R-F-advance-io-ensures-as-written generics.R.Value generics.F.Value generics.R-Rule generics.R-Drop generics.F-Future gener
```

## server_hides_pause

source: `b0bac0f48c15083a`

```
error: as printed, the two types differ only where one has `false` (expected), right after `… generics.R-Rule.allows generics.R-Rule.ends) known.args.now known.
```

## server_ignores_late

source: `3129552423c7d3bd`

```
error: `is_over` has goals that its tactic doesn't prove
goal returns, line 70 : ⟦specs.IsOver result slot.now now⟧ where slot = args.slot, now = args.now, result = false
```

## server_ignores_news

source: `489779ba1e569118`

```
error: as printed, the two types differ only where one has `false` (expected), right after `get_or (set known.loop-index.ready way.number.result`, and the other
```

## server_leaks

source: `1de7e4d3ba2d1007`

```
error: as printed, the two sides first differ where one has `known.in-Some.field-0.descriptor` (left), right after `Advanced (rule_of generics.R-Rule.allows gen
error: expected type `Visit (rule_of generics.R-Rule.allows generics.R-Rule.ends) listener epoll number 0 (settled known.in-Some.field-0.driver.talk) known.in-S
error: expected type `Taken (rule_of generics.R-Rule.allows generics.R-Rule.ends) known.args.now known.args.is_ready known.advance-after.result.1 (Some (known.i
```

## server_other_connection

source: `2bc9ae3c94ca9f40`

```
error: as printed, the two types differ only where one has `OwnStep (Continuing generics.R-Rule.allows 1 known.args.now known.loop-used.driver known.loop-used.i
error: as printed, the two types differ only where one has `known.args.self.descriptor` (expected), right after `Continues generics.R-Rule.allows`, and the othe
error: as printed, the two types differ only where one has `1` (expected), right after `Talks generics.R-Rule.allows`, and the other has `known.args.self.descri
```

## server_sleeps_anyway

source: `7d6904877e1933d2`

```
error: `is_any` has goals that its tactic doesn't prove
goal returns-then-paused, line 212 : ⟦specs.IsAny result paused.now⟧ where paused = args.paused, result = false
```

## server_wrong_mark

source: `dccdabcc3b5e71c5`

```
error: as printed, the two types first differ where one has `After (Greeting (rule_of generics.R-Rule.allows generics.R-Rule.ends) known.in-Some.field-0 known.i
error: as printed, the two types first differ where one has `known.loop-number.number` (expected), right after `… generics.R-Rule.ends) known.in-Some.field-0 kn
```

## server_wrong_time

source: `519c3d6bf74e12b9`

```
error: as printed, the two types first differ where one has `After (Taking (rule_of generics.R-Rule.allows generics.R-Rule.ends) (option-Option-make-None {𝓁} ℕ)
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `After (Taken (rule_of generics.R-Rule.allows gen
```

## web_drips

source: `b5703939dcb61beb`

```
error: expected type `LIMIT-value {𝓁} ≡ time_limit`, but this has type `LIMIT-value {𝓁} ≡ LIMIT-value {𝓁}`
```

## web_hangs_up

source: `2f26f531766e77ad`

```
error: `needs.converse-returns-then-not-stays-goal`: module `Rattle.web_hangs_up.crate.needs` has no `converse-returns-then-not-stays-goal` that can be named fr
error: record `needs.converse-known-18` has no field `if-not-stays`
error: `converse` has goals that its tactic doesn't prove
goal returns-then-stays, line 67 : (converse-clauses args.stream).ensures borrow-send.new
```

## web_ignores_rest

source: `0947ae43c344d9b4`

```
error: computed as far as they go, the two types differ only where one has `way.split_at-request` (expected) and the other has `way.split_at` (found), in 15 pla
```

## web_impatient

source: `e12b8fb259db8be0`

```
error: record `needs.receive-known-6` has no field `if-size-lt4096`
error: record `needs.receive-known-19` has no field `if-size-lt4096`
error: `receive` has goals that its tactic doesn't prove
goal returns, line 89 : (receive-clauses args.stream args.place).ensures (Received-make-Whole loop-size.size)
```

## web_keeps_talking

source: `9ca58f9aa4c9418b`

```
error: as printed, the two types differ only where one has `way.persists-stays.result` (expected), right after `known.match.value.now ≡ respond`, and the other 
```

## web_misplaces

source: `d0ba125f750c6aeb`

```
error: expected type `known.split_at-then-not-is_ready.result.0.now ≡ ?2 this_target known`
```

## web_pretends_whole

source: `ca971ee20cee91d9`

```
error: computed as far as they go, the two types are `known.loop-size.size ≤ 4608 × Path (List ℕ) known.args.stream.new.talk.received (known.args.str…[1250 byte
```

## web_repeats_response

source: `99c4cd21078b9721`

```
error: as printed, the two types first differ where one has `known.borrow-receive.new.talk` (expected), right after `Sent known.await-is_sent.result`, and the o
error: `converse` has goals that its tactic doesn't prove
goal send-2-requires-clause-allowed, line 66 : ⟦specs.MayAnswer stream.old.talk response.now⟧ where stream = { old = borrow-send.new; new = borrow-send-2.new; }
```

## web_skips

source: `62ad6705b9b2a296`

```
error: as printed, the two types first differ where one has `known.await-count.result.count` (expected), right after `take (known.loop-start.start +`, and the o
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## web_waits_long

source: `74d14e01402b1591`

```
error: expected type `LIMIT-value {𝓁} ≡ time_limit`, but this has type `LIMIT-value {𝓁} ≡ LIMIT-value {𝓁}`
```

## web_wrong_request

source: `304ad76cd2370bf4`

```
error: as printed, the two types differ only where one has `way.split_at-request.result.0.now` (expected), right after `known.match.value.now ≡ respond way.pers
```
