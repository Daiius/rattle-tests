# 壊した版の検査結果

check.sh が書き出す（手で直さない）。Rattle の commit は `3237c1496bb7566637d2bacf51c67d8c984d4e56`。

## driver_carries_over

source: `ace36ea66c6b178b`

```
error: `record {if-was_read-is_read : record {is : Equal {𝓁} Bool (beq known.in-Some.field-0.0 way.is_read.result) true}}` has no field `value-is` — its fields 
```

## driver_claims_all

source: `f16fc399061e074d`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 523 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand args.now match-write.value
```

## driver_closes_stream

source: `c280c607b40bf2e8`

```
error: computed as far as they go, the two types differ only where one has `known.args.errand.file` (expected) and the other has `0` (found)
error: `handle` has goals that its tactic doesn't prove
goal close-always, line 555 : AtEveryEvent (λ now. os-linux-close-io-always-as-written { } io.old now this-call 0) (λ now. handle-io-always-as-written { } io.ol
```

## driver_confuses_again

source: `5df4fa87c33656ca`

```
error: `perform` has goals that its tactic doesn't prove
goal returns-then-is_read, line 514 : perform-io-ensures-as-written { } io.old read.io (at_return this-call) args.descriptor args.errand args.now match-read.val
```

## driver_cuts_early

source: `1de074125264669e`

```
error: `is_past` has goals that its tactic doesn't prove
goal returns, line 385 : ⟦result ≡ specs.is_late limit since now⟧ where limit = args.limit, since = args.since, now = args.now, result = after-if-now-since.valu
```

## driver_follows_symlinks

source: `529207dfc87ecaaa`

```
error: as printed, the two types first differ where one has `4294967196` (expected), right after `request "openat2" (`, and the other has `AT_FDCWD` (found)
error: `handle` has goals that its tactic doesn't prove
goal openat2-answer-always, line 541 : AtEveryEvent (λ now. os-linux-openat2-io-always-as-written { } io.old now this-call 4294967196 split_at.result.0 { now = 
goal returns-then-answer-lt0, line 543 : handle-io-ensures-as-written { } io.old openat2-answer.io (at_return this-call) args.errand { bytes = replicate 512 0; 
```

## driver_forgets_start

source: `54ab3508fe155b63`

```
error: `record {branch : Either {𝓁, 0, 0} record {in-Each : record {field-0 : ℕ; is : Equal {𝓁} Limit-Value known.args.errand.limit (Limit-make-Each {𝓁} field-0
```

## driver_forgets_taking

source: `18b7b91691983269`

```
error: `impl-Driver-R-take-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 240 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Asked in-Asked.field-0; tol
```

## driver_hides_failure

source: `006934d351a198e9`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 523 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand args.now match-write.value
```

## driver_hides_late

source: `3b5408d88a53de49`

```
error: computed as far as they go, the two types differ only where one has `false` (expected) and the other has `true` (found), in 9 places
error: as printed, the two sides first differ where one has `true` (left), right after `… record {bytes = replicate {A = ℕ} 512 0; count = 0; is_late =`, and th
```

## driver_hides_open

source: `46c8cf2159ba3da0`

```
error: `handle` has goals that its tactic doesn't prove
goal returns-then-answer-lt0, line 543 : handle-io-ensures-as-written { } io.old openat2-answer.io (at_return this-call) args.errand { bytes = replicate 512 0; 
```

## driver_hides_read_error

source: `1ead3288130bb7ea`

```
error: as printed, the two types first differ where one has `(worked 0 [])` (expected), right after `settled (filed (loading known.args.errand.file known.args.e
```

## driver_hides_time

source: `827424d56864d2a4`

```
error: as printed, the two types differ only where one has `known.args.now` (expected), right after `Gave (order_of known.in-Some.field-0)`, and the other has `
```

## driver_keeps_answer

source: `35c30c85c2577e0b`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 216 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Done in-Done.field-0; told 
```

## driver_keeps_start

source: `b80840cddaf4339c`

```
error: `carry` has goals that its tactic doesn't prove
goal returns, line 361 : ⟦result ≡ specs.carried (specs.reading limit) since now⟧ where limit = args.limit, since = args.since, now = args.now, result = args.si
```

## driver_loses_errand

source: `a2a02b4eea81c7e4`

```
error: computed as far as they go, the two values differ only where one has `wait_in ((known.at-invariant_of-self.before.before.before).at-perform-answer-requir
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal invariant_of-self, line 301 : Driver-invariant-Driver-as-written generics.R.Value { R-Rule = generics.R-Rule; } fields_of-self.mailbox fields_of-self.done 
```

## driver_makes_up

source: `ff1ce1d21d0994a6`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal returns-else-phase, line 224 : ⟦key : (state.new.told.name ≡ state.old.told.name) × (state.new.done ≡ state.old.done); name : told.new.name ≡ told.old.name
```

## driver_never_late

source: `8a77ce2ea32710a1`

```
error: `is_past` has goals that its tactic doesn't prove
goal returns, line 385 : ⟦result ≡ specs.is_late limit since now⟧ where limit = args.limit, since = args.since, now = args.now, result = false
```

## driver_other_file

source: `cbb503f665d6c311`

```
error: as printed, the two types first differ where one has `worked` (expected), right after `settled (filed (opening (take known.args.errand.size known.args.er
```

## driver_resets_start

source: `a592168c35dad817`

```
error: `carry` has goals that its tactic doesn't prove
goal returns, line 361 : ⟦result ≡ specs.carried (specs.reading limit) since now⟧ where limit = args.limit, since = args.since, now = args.now, result = args.no
```

## driver_restarts_clock

source: `40f2b5391086dfc1`

```
error: computed as far as they go, the two values differ only where one has `known.match-since.since` (found) and the other has `known.args.now` (required)
```

## driver_twice

source: `96266667d4ae8c64`

```
error: expected type `known.io.old ++ call ∷ [] ≡ now`, but this has type `known.perform.io ++ call ∷ [] ≡ now`
error: as printed, the two types differ only where one has `known.io.old` (expected), at the start, and the other has `known.perform.io` (found)
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal perform-always, line 295 : AtEveryEvent (λ now. perform-io-always-as-written { } io.old now this-call args.descriptor in-Some.field-0 args.now) (λ now. imp
```

## driver_waits_for_file

source: `9e350861cfe4550d`

```
error: record `needs.impl-Driver-R-work-known-17` has no field `is_on_file`
error: record `needs.impl-Driver-R-work-known-19` has no field `is_on_file`
error: record `needs.impl-Driver-R-work-known-22` has no field `is_on_file`
error: `needs.impl-Driver-R-work-returns-then-is_on_file-goal`: module `Rattle.driver_waits_for_file.crate.needs` has no `impl-Driver-R-work-returns-then-is_on_
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal begin-since-requires, line 293 : ⟦specs.is_on_file errand.kind ≡ false⟧ where errand = in-Some.field-0
goal perform-answer-requires, line 295 : perform-io-requires-as-written { } io.old this-call args.descriptor in-Some.field-0 args.now
```

## driver_wrong_bytes

source: `656d23fbb7044d2c`

```
error: `perform` has goals that its tactic doesn't prove
goal write-always, line 521 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call args.descriptor split_at-wanted.result.0) (λ now. perf
goal returns, line 524 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand args.now match-write.value
```

## echo_greets

source: `9065bf4f2a8d6675`

```
error: record `needs.echo-known-2` has no field `loop-start` — the fields that can be named here are `this-call`, `args`, `requires`, `target`, `target-width`, 
error: `echo` has goals that its tactic doesn't prove
goal loop-answer-init, line 36 : echo.loop-answer { this-call = this-call; args = args; opened = args.opened; stream = borrow-write.new; stream-initial = borrow
goal write-2-requires-clause-allowed, line 45 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.writing bytes.now limit)⟧ where self = { old = loop-start.st
```

## echo_hangs_up

source: `792918e3cee2ae5e`

```
error: `needs.echo-loop-answer-preserved-goal`: module `Rattle.echo_hangs_up.crate.needs` has no `echo-loop-answer-preserved-goal` that can be named from here (
error: `echo` has goals that its tactic doesn't prove
goal returns, line 50 : (echo-clauses args.stream args.opened).ensures loop-start.stream
```

## echo_reads_ahead

source: `332951fdb0d7d732`

```
error: expected type `known.borrow-read.new.id ≡ ?0 this_target known`, but this has type `known.loop-answer.stream.id ≡ known.args.stream.id`
error: `echo` has goals that its tactic doesn't prove
goal read-2-requires-clause-allowed, line 37 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.reading limit)⟧ where self = { old = borrow-read.new; new = b
goal loop-start-init, line 43 : echo.loop-start { this-call = this-call; args = args; opened = args.opened; stream = borrow-read-2.new; answer = await-answer.re
```

## echo_repeats

source: `dfa8e9abc02b3032`

```
error: as printed, the two types differ only where one has `drop 0 known.split_at-arrived.result.0.now ≡ ?0 this_target known` (expected), right after `known.lo
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `0` (expected), right after `known.loop-start.stream.talk.sent ++ take known.await-count.result.coun
```

## echo_skips

source: `36418f42c24691ac`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `(known.await-count.result.count + 1)` (expected), right after `… known.split_at-arrived.result.0.no
```

## echo_waits_long

source: `ba0d1c7b935897f5`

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

source: `453de709c2ba4fb1`

```
error: record `needs.impl-Running-R-F-advance-known-17` has no field `work`
error: this tuple has 3 components but its type has 5 (`×` is flat: `(a , b , c)` is one triple)
```

## server_greedy

source: `630be47067395b67`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: `impl-Running-R-F-advance` has goals that its tactic doesn't prove
goal returns, line 59 : impl-Running-R-F-advance-io-ensures-as-written generics.R.Value generics.F.Value generics.R-Rule generics.R-Drop generics.F-Future gener
```

## server_hides_pause

source: `db490e5958119a88`

```
error: as printed, the two types differ only where one has `false` (expected), right after `… generics.R-Rule.allows generics.R-Rule.ends) known.args.now known.
```

## server_ignores_late

source: `1bab75fddf90d48e`

```
error: `is_over` has goals that its tactic doesn't prove
goal returns, line 70 : ⟦specs.IsOver result slot.now now⟧ where slot = args.slot, now = args.now, result = false
```

## server_ignores_news

source: `e35ea631e0225d5a`

```
error: as printed, the two types differ only where one has `false` (expected), right after `get_or (set known.loop-index.ready way.number.result`, and the other
```

## server_leaks

source: `f6f7f9b141081ab2`

```
error: as printed, the two sides first differ where one has `known.in-Some.field-0.descriptor` (left), right after `Advanced (rule_of generics.R-Rule.allows gen
error: expected type `Visit (rule_of generics.R-Rule.allows generics.R-Rule.ends) listener epoll number 0 (settled known.in-Some.field-0.driver.talk) known.in-S
error: expected type `Taken (rule_of generics.R-Rule.allows generics.R-Rule.ends) known.args.now known.args.is_ready known.advance-after.result.1 (Some (known.i
```

## server_lies_start

source: `ae49f190e30d7fe7`

```
error: computed as far as they go, the two types differ only where one has `known.args.now` (expected) and the other has `None` (found)
error: `welcome` has goals that its tactic doesn't prove
goal begin-requires, line 132 : ⟦pre self.now arguments⟧ where self = { now = args.begin.now; }, arguments = (open-stream.result.0, option-Option-make-None ℕ)
```

## server_other_connection

source: `c8adc645e3b47bb4`

```
error: as printed, the two types differ only where one has `OwnStep (Continuing generics.R-Rule.allows 1 known.args.now known.loop-used.driver known.loop-used.i
error: as printed, the two types differ only where one has `known.args.self.descriptor` (expected), right after `Continues generics.R-Rule.allows`, and the othe
error: as printed, the two types differ only where one has `1` (expected), right after `Talks generics.R-Rule.allows`, and the other has `known.args.self.descri
```

## server_sleeps_anyway

source: `f24db08a1def9a4a`

```
error: `is_any` has goals that its tactic doesn't prove
goal returns-then-paused, line 216 : ⟦specs.IsAny result paused.now⟧ where paused = args.paused, result = false
```

## server_wrong_mark

source: `bfeddf0c551b05d2`

```
error: as printed, the two types first differ where one has `After (Greeting (rule_of generics.R-Rule.allows generics.R-Rule.ends) known.in-Some.field-0 known.i
error: as printed, the two types first differ where one has `known.loop-number.number` (expected), right after `… generics.R-Rule.ends) known.in-Some.field-0 kn
```

## server_wrong_start

source: `3ebf59ae2e24cf73`

```
error: as printed, the two types first differ where one has `settled` (expected), right after `… known.args.listener known.args.epoll known.args.number known.de
error: `welcome` has goals that its tactic doesn't prove
goal begin-requires, line 132 : ⟦pre self.now arguments⟧ where self = { now = args.begin.now; }, arguments = (open-stream.result.0, args.now)
```

## server_wrong_time

source: `774ed368c8b637cf`

```
error: as printed, the two types first differ where one has `After (Taking (rule_of generics.R-Rule.allows generics.R-Rule.ends) (option-Option-make-None {𝓁} ℕ)
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `After (Taken (rule_of generics.R-Rule.allows gen
```

## web_any_path

source: `e3156ad1b36ca486`

```
error: expected type `is_string (known.args.name.now ++ 0 ∷ []) ≡ ?1 this_target known`, but this has type `is_string (path_of known.args.name.now) ≡ true`
error: `fetch` has goals that its tactic doesn't prove
goal open_file-requires-clause-allowed, line 151 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.on_file (specs.opening path.now))⟧ where self = { old = a
goal returns-then-is_failed, line 153 : (fetch-clauses args.stream args.name args.contents).ensures (option-Option-make-None ℕ)
goal loop-count-init, line 156 : fetch.loop-count { this-call = this-call; args = args; stream = { old = borrow-open_file.new; new = args.stream.new; }; name = 
```

## web_closes_twice

source: `52693c658a1e84b6`

```
error: `fetch` has goals that its tactic doesn't prove
goal close_file-3-requires-clause-allowed, line 167 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.on_file (specs.closing file))⟧ where self = { old = bo
goal close_file-3-requires-clause-apt, line 167 : ⟦specs.Suits self.old.talk.held (specs.closing file)⟧ where self = { old = borrow-close_file-2.new; new = args
```

## web_drips

source: `5c77820b4203103c`

```
error: as printed, the two types differ only where one has `LIMIT-value {𝓁}` (expected), at the start, and the other has `time_limit` (found)
error: expected type `LIMIT-value {𝓁} ≡ time_limit`, but this has type `LIMIT-value {𝓁} ≡ LIMIT-value {𝓁}`
```

## web_forgets_age

source: `eebe3df85f69d713`

```
error: as printed, the two types first differ where one has `way.in-Whole.field-1` (expected), right after `is_late lifetime known.args.opened`, and the other h
```

## web_hangs_up

source: `9708dd0eddb019a3`

```
error: `needs.converse-returns-then-not-stays-goal`: module `Rattle.web_hangs_up.crate.needs` has no `converse-returns-then-not-stays-goal` that can be named fr
error: record `needs.converse-known-25` has no field `if-not-stays`
error: `converse` has goals that its tactic doesn't prove
goal returns-then-stays, line 79 : (converse-clauses args.stream args.opened).ensures match.stream
```

## web_head_with_body

source: `4523afe61f46c26d`

```
error: computed as far as they go, the two types differ only where one has `known.args.with_body` (expected) and the other has `true` (found)
```

## web_hides_file_error

source: `71fd0efe9c633d91`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-count-eq0, line 161 : (fetch-clauses args.stream args.name args.contents).ensures (option-Option-make-Some ℕ loop-count.count)
```

## web_ignores_file

source: `38a434697c2b1829`

```
error: as printed, the two types differ only where one has `file_response known.args.stays known.args.request.now known.args.name.now known.args.with_body (foun
```

## web_ignores_rest

source: `d2d5045212764ef6`

```
error: expected type `persists known.split_at-request.result.0.now ≡ ?1 this_target known yes`, but this has type `persists known.split_at.result.0.now ≡ true`
error: as printed, the two types first differ where one has `way.split_at-request.result.0.now` (expected), right after `persists`, and the other has `way.split
error: `converse` has goals that its tactic doesn't prove
goal send_file-requires-clause-stays, line 71 : ⟦stays ≡ true → specs.persists request.now ≡ true⟧ where stays = may_stay-stays.result, request = split_at-reque
```

## web_impatient

source: `22da9f8ee1553417`

```
error: record `needs.receive-known-7` has no field `if-size-lt4096`
error: record `needs.receive-known-20` has no field `if-size-lt4096`
error: `receive` has goals that its tactic doesn't prove
goal returns, line 115 : (receive-clauses args.stream args.place).ensures (Received-make-Whole loop-size.size loop-size.heard)
```

## web_keeps_talking

source: `c5f5b13c91a872c0`

```
error: as printed, the two types first differ where one has `false` (expected), right after `respond`, and the other has `known.may_stay-stays.result` (found)
error: as printed, the two types first differ where one has `false` (expected), right after `respond`, and the other has `way.may_stay-stays.result` (found)
```

## web_leaks_file

source: `81f46e4fd05140bb`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns, line 166 : (fetch-clauses args.stream args.name args.contents).ensures (option-Option-make-Some ℕ loop-count.count)
```

## web_leaks_on_end

source: `808c339b95773695`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-count-eq0, line 160 : (fetch-clauses args.stream args.name args.contents).ensures if-is_failed-then-count-eq0.value
```

## web_miscounts

source: `21d92a7281d828a7`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## web_misplaces

source: `1bb68109151a22de`

```
error: expected type `known.split_at-then-not-is_ready.result.0.now ≡ ?2 this_target known`
```

## web_mixes_limits

source: `e153f49625f24297`

```
error: as printed, the two types differ only where one has `IDLE-value {𝓁}` (expected), at the start, and the other has `time_limit` (found)
error: `idle_limit` ≟ `LIMIT-value {𝓁} ⦃this_target = this_target⦄`: does not hold (this comparison, made at this position, had to wait for a metavariable; it f
```

## web_never_enough

source: `fcb063c7a276ace7`

```
error: `may_stay` has goals that its tactic doesn't prove
goal returns, line 90 : ⟦result ≡ true → specs.MayStay request.now served opened heard⟧ where request = args.request, served = args.served, opened = args.opened
```

## web_never_old

source: `88145d6b41df145c`

```
error: `may_stay` has goals that its tactic doesn't prove
goal returns, line 90 : ⟦result ≡ true → specs.MayStay request.now served opened heard⟧ where request = args.request, served = args.served, opened = args.opened
```

## web_other_descriptor

source: `ee7f18c5aec42b49`

```
error: `fetch` has goals that its tactic doesn't prove
goal load-requires-clause-apt, line 158 : ⟦specs.Suits self.old.talk.held (specs.loading file size)⟧ where self = { old = loop-count.stream; new = borrow-load.n
```

## web_pretends_whole

source: `e1c37bed961197b3`

```
error: computed as far as they go, the two types are `Path (Option ℕ) known.args.stream.new.talk.heard known.loop-size.heard × Path Bool known.args.str…[1358 by
```

## web_repeats_response

source: `4e82cfe2eec124da`

```
error: expected type `one.borrow-send.new.id ≡ ?5 this_target known way one`, but this has type `known.borrow-receive.new.id ≡ known.args.stream.id`
error: as printed, the two types differ only where one has `known.borrow-receive.new.talk` (expected), right after `Steady one.await-is_sent-in-None.result`, an
error: `converse` has goals that its tactic doesn't prove
goal send-in-None-requires-clause-allowed, line 74 : ⟦specs.MayAnswer stream.old.talk response.now⟧ where stream = { old = borrow-send.new; new = borrow-send-in
```

## web_shares_time

source: `8119dc188865995c`

```
error: computed as far as they go, the two sides are `Each 10` (left) and `Total 10` (right)
```

## web_skips

source: `88fa12c3131403dd`

```
error: as printed, the two types first differ where one has `known.await-count.result.count` (expected), right after `take (known.loop-start.start +`, and the o
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## web_trusts_short_read

source: `327735cbc1cfdc7e`

```
error: `fetch` has goals that its tactic doesn't prove
goal close_file-requires-clause-allowed, line 160 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.on_file (specs.closing file))⟧ where self = { old = borr
goal returns-then-count-lt512, line 161 : (fetch-clauses args.stream args.name args.contents).ensures if-is_failed-then-count-lt512.value
```

## web_waits_idle

source: `9eea6658056baee8`

```
error: computed as far as they go, the two sides are `Each 10` (left) and `Each 3600` (right)
```

## web_waits_long

source: `a2d009463a0b4da2`

```
error: as printed, the two types differ only where one has `LIMIT-value {𝓁}` (expected), at the start, and the other has `time_limit` (found)
error: expected type `LIMIT-value {𝓁} ≡ time_limit`, but this has type `LIMIT-value {𝓁} ≡ LIMIT-value {𝓁}`
```

## web_wrong_file

source: `a214242f99e33533`

```
error: as printed, the two types differ only where one has `104 ∷ 101 ∷ 108 ∷ 108 ∷ 111 ∷ 46 ∷ 104 ∷ 116 ∷ 109 ∷ 108 ∷ [] ≡ ?6 this_target known`
error: `fetch` has goals that its tactic doesn't prove
goal open_file-requires-clause-allowed, line 151 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.on_file (specs.opening path.now))⟧ where self = { old = a
goal returns-then-is_failed, line 153 : (fetch-clauses args.stream args.name args.contents).ensures (option-Option-make-None ℕ)
goal loop-count-init, line 156 : fetch.loop-count { this-call = this-call; args = args; stream = { old = borrow-open_file.new; new = args.stream.new; }; name = 
```

## web_wrong_request

source: `783c88f2bdaaa05f`

```
error: as printed, the two types first differ where one has `(empty_list {𝓁, 0} {A = ℕ})` (expected), right after `respond known.may_stay-stays.result`
error: as printed, the two types first differ where one has `(empty_list {𝓁, 0} {A = ℕ})` (expected), right after `respond way.may_stay-stays.result`
```
