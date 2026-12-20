# 壊した版の検査結果

check.sh が書き出す（手で直さない）。Rattle の commit は `3237c1496bb7566637d2bacf51c67d8c984d4e56`。

## driver_carries_over

source: `59096fe96855de13`

```
error: `record {if-was_read-is_read : record {is : Equal {𝓁} Bool (beq known.in-Some.field-0.0 way.is_read.result) true}}` has no field `value-is` — its fields 
```

## driver_claims_all

source: `b72391f9cd4dc31f`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 504 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## driver_closes_stream

source: `64294ef52c7b0440`

```
error: computed as far as they go, the two types differ only where one has `known.args.errand.file` (expected) and the other has `0` (found)
error: `handle` has goals that its tactic doesn't prove
goal close-always, line 536 : AtEveryEvent (λ now. os-linux-close-io-always-as-written { } io.old now this-call 0) (λ now. handle-io-always-as-written { } io.ol
```

## driver_confuses_again

source: `4ae15e8184e9bc1c`

```
error: `perform` has goals that its tactic doesn't prove
goal returns-then-is_read, line 495 : perform-io-ensures-as-written { } io.old read.io (at_return this-call) args.descriptor args.errand match-read.value
```

## driver_cuts_early

source: `d11536e46902a61c`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 366 : ⟦result ≡ specs.is_late (specs.seconds_of limit) since now⟧ where limit = args.limit, since = args.since, now = args.now, result = afte
```

## driver_follows_symlinks

source: `c54dc8430a4f91e1`

```
error: as printed, the two types first differ where one has `4294967196` (expected), right after `request "openat2" (`, and the other has `AT_FDCWD` (found)
error: `handle` has goals that its tactic doesn't prove
goal openat2-answer-always, line 522 : AtEveryEvent (λ now. os-linux-openat2-io-always-as-written { } io.old now this-call 4294967196 split_at.result.0 { now = 
goal returns-then-answer-lt0, line 524 : handle-io-ensures-as-written { } io.old openat2-answer.io (at_return this-call) args.errand { bytes = replicate 512 0; 
```

## driver_forgets_start

source: `5e5d0714cecaa7e1`

```
error: `record {branch : Either {𝓁, 0, 0} record {in-Each : record {field-0 : ℕ; is : Equal {𝓁} Limit-Value known.args.errand.limit (Limit-make-Each {𝓁} field-0
```

## driver_forgets_taking

source: `1572d51ea459a923`

```
error: `impl-Driver-R-take-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 238 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Asked in-Asked.field-0; tol
```

## driver_hides_failure

source: `734222302c883c24`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 504 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## driver_hides_late

source: `6a52b0abe8187d8f`

```
error: computed as far as they go, the two types differ only where one has `false` (expected) and the other has `true` (found), in 7 places
error: as printed, the two sides first differ where one has `true` (left), right after `… record {bytes = replicate {A = ℕ} 512 0; count = 0; is_late =`, and th
```

## driver_hides_open

source: `fbea715fe897a3f9`

```
error: `handle` has goals that its tactic doesn't prove
goal returns-then-answer-lt0, line 524 : handle-io-ensures-as-written { } io.old openat2-answer.io (at_return this-call) args.errand { bytes = replicate 512 0; 
```

## driver_hides_read_error

source: `202604b39464eb12`

```
error: as printed, the two types first differ where one has `(worked 0 [])` (expected), right after `settled (filed (loading known.args.errand.file known.args.e
```

## driver_keeps_answer

source: `4b305e2146c77a4c`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 214 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Done in-Done.field-0; told 
```

## driver_loses_errand

source: `55438a87b4e4df2d`

```
error: computed as far as they go, the two values differ only where one has `wait_in ((known.at-invariant_of-self.before.before.before).at-perform-answer-requir
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal invariant_of-self, line 299 : Driver-invariant-Driver-as-written generics.R.Value { R-Rule = generics.R-Rule; } fields_of-self.mailbox fields_of-self.done 
```

## driver_makes_up

source: `a3bb57901ae48346`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal returns-else-phase, line 222 : ⟦key : (state.new.told.name ≡ state.old.told.name) × (state.new.done ≡ state.old.done); name : told.new.name ≡ told.old.name
```

## driver_never_late

source: `8fa1e90f4667cd82`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 366 : ⟦result ≡ specs.is_late (specs.seconds_of limit) since now⟧ where limit = args.limit, since = args.since, now = args.now, result = fals
```

## driver_other_file

source: `c5297ae9632f0c84`

```
error: as printed, the two types first differ where one has `worked` (expected), right after `settled (filed (opening (take known.args.errand.size known.args.er
```

## driver_restarts_clock

source: `3270d3952a4e35b8`

```
error: computed as far as they go, the two values differ only where one has `known.match-since.since` (found) and the other has `known.args.now` (required)
```

## driver_twice

source: `842865d2839d07b6`

```
error: expected type `known.io.old ++ call ∷ [] ≡ now`, but this has type `known.perform.io ++ call ∷ [] ≡ now`
error: as printed, the two types differ only where one has `known.io.old` (expected), at the start, and the other has `known.perform.io` (found)
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal perform-always, line 293 : AtEveryEvent (λ now. perform-io-always-as-written { } io.old now this-call args.descriptor in-Some.field-0) (λ now. impl-Driver-
```

## driver_waits_for_file

source: `b68adb91b1298bb4`

```
error: record `needs.impl-Driver-R-work-known-17` has no field `is_on_file`
error: record `needs.impl-Driver-R-work-known-19` has no field `is_on_file`
error: record `needs.impl-Driver-R-work-known-22` has no field `is_on_file`
error: `needs.impl-Driver-R-work-returns-then-is_on_file-goal`: module `Rattle.driver_waits_for_file.crate.needs` has no `impl-Driver-R-work-returns-then-is_on_
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal begin-since-requires, line 291 : ⟦specs.is_on_file errand.kind ≡ false⟧ where errand = in-Some.field-0
goal perform-answer-requires, line 293 : perform-io-requires-as-written { } io.old this-call args.descriptor in-Some.field-0
```

## driver_wrong_bytes

source: `c27e55d8afb9e255`

```
error: `perform` has goals that its tactic doesn't prove
goal write-always, line 502 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call args.descriptor split_at-wanted.result.0) (λ now. perf
goal returns, line 505 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand match-write.value
```

## echo_greets

source: `f1b2b71ad2da2864`

```
error: record `needs.echo-known-2` has no field `loop-start` — the fields that can be named here are `this-call`, `args`, `requires`, `target`, `target-width`, 
error: `echo` has goals that its tactic doesn't prove
goal loop-answer-init, line 36 : echo.loop-answer { this-call = this-call; args = args; stream = borrow-write.new; stream-initial = borrow-write.new; target = t
goal write-2-requires-clause-allowed, line 45 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.writing bytes.now limit)⟧ where self = { old = loop-start.st
```

## echo_hangs_up

source: `7eb340cca4ac465c`

```
error: `needs.echo-loop-answer-preserved-goal`: module `Rattle.echo_hangs_up.crate.needs` has no `echo-loop-answer-preserved-goal` that can be named from here (
error: `echo` has goals that its tactic doesn't prove
goal returns, line 50 : (echo-clauses args.stream).ensures loop-start.stream
```

## echo_reads_ahead

source: `e765e6ee5f076855`

```
error: expected type `known.borrow-read.new.id ≡ ?0 this_target known`, but this has type `known.loop-answer.stream.id ≡ known.args.stream.id`
error: `echo` has goals that its tactic doesn't prove
goal read-2-requires-clause-allowed, line 37 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.reading limit)⟧ where self = { old = borrow-read.new; new = b
goal loop-start-init, line 43 : echo.loop-start { this-call = this-call; args = args; stream = borrow-read-2.new; answer = await-answer.result; arrived = split_
```

## echo_repeats

source: `805ed9cbad9b62d9`

```
error: as printed, the two types differ only where one has `drop 0 known.split_at-arrived.result.0.now ≡ ?0 this_target known` (expected), right after `known.lo
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `0` (expected), right after `known.loop-start.stream.talk.sent ++ take known.await-count.result.coun
```

## echo_skips

source: `50299ba4e582bb13`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `(known.await-count.result.count + 1)` (expected), right after `… known.split_at-arrived.result.0.no
```

## echo_waits_long

source: `a03254a65fcdceeb`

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

source: `e3f36afcec030ce1`

```
error: record `needs.impl-Running-R-F-advance-known-17` has no field `work`
error: this tuple has 3 components but its type has 5 (`×` is flat: `(a , b , c)` is one triple)
```

## server_greedy

source: `3d55e919ed69459e`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: `impl-Running-R-F-advance` has goals that its tactic doesn't prove
goal returns, line 59 : impl-Running-R-F-advance-io-ensures-as-written generics.R.Value generics.F.Value generics.R-Rule generics.R-Drop generics.F-Future gener
```

## server_hides_pause

source: `f35033d5cb99bbfe`

```
error: as printed, the two types differ only where one has `false` (expected), right after `… generics.R-Rule.allows generics.R-Rule.ends) known.args.now known.
```

## server_ignores_late

source: `aa29f994deff39e7`

```
error: `is_over` has goals that its tactic doesn't prove
goal returns, line 70 : ⟦specs.IsOver result slot.now now⟧ where slot = args.slot, now = args.now, result = false
```

## server_ignores_news

source: `d2d692a07b3e0684`

```
error: as printed, the two types differ only where one has `false` (expected), right after `get_or (set known.loop-index.ready way.number.result`, and the other
```

## server_leaks

source: `233541f814a1a5ed`

```
error: as printed, the two sides first differ where one has `known.in-Some.field-0.descriptor` (left), right after `Advanced (rule_of generics.R-Rule.allows gen
error: expected type `Visit (rule_of generics.R-Rule.allows generics.R-Rule.ends) listener epoll number 0 (settled known.in-Some.field-0.driver.talk) known.in-S
error: expected type `Taken (rule_of generics.R-Rule.allows generics.R-Rule.ends) known.args.now known.args.is_ready known.advance-after.result.1 (Some (known.i
```

## server_other_connection

source: `43df8af508b60fd7`

```
error: as printed, the two types differ only where one has `OwnStep (Continuing generics.R-Rule.allows 1 known.args.now known.loop-used.driver known.loop-used.i
error: as printed, the two types differ only where one has `known.args.self.descriptor` (expected), right after `Continues generics.R-Rule.allows`, and the othe
error: as printed, the two types differ only where one has `1` (expected), right after `Talks generics.R-Rule.allows`, and the other has `known.args.self.descri
```

## server_sleeps_anyway

source: `fab2e75cf0102b75`

```
error: `is_any` has goals that its tactic doesn't prove
goal returns-then-paused, line 216 : ⟦specs.IsAny result paused.now⟧ where paused = args.paused, result = false
```

## server_wrong_mark

source: `fcbc1f9fa3b18bfa`

```
error: as printed, the two types first differ where one has `After (Greeting (rule_of generics.R-Rule.allows generics.R-Rule.ends) known.in-Some.field-0 known.i
error: as printed, the two types first differ where one has `known.loop-number.number` (expected), right after `… generics.R-Rule.ends) known.in-Some.field-0 kn
```

## server_wrong_time

source: `dab7ce375f74d323`

```
error: as printed, the two types first differ where one has `After (Taking (rule_of generics.R-Rule.allows generics.R-Rule.ends) (option-Option-make-None {𝓁} ℕ)
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `After (Taken (rule_of generics.R-Rule.allows gen
```

## web_any_path

source: `bd64c0bd40b9496f`

```
error: expected type `is_string (known.args.name.now ++ 0 ∷ []) ≡ ?1 this_target known`, but this has type `is_string (path_of known.args.name.now) ≡ true`
error: `fetch` has goals that its tactic doesn't prove
goal open_file-requires-clause-allowed, line 129 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.on_file (specs.opening path.now))⟧ where self = { old = a
goal returns-then-is_failed, line 131 : (fetch-clauses args.stream args.name args.contents).ensures (option-Option-make-None ℕ)
goal loop-count-init, line 134 : fetch.loop-count { this-call = this-call; args = args; stream = { old = borrow-open_file.new; new = args.stream.new; }; name = 
```

## web_closes_twice

source: `3a3d5b36cfeda2ba`

```
error: `fetch` has goals that its tactic doesn't prove
goal close_file-3-requires-clause-allowed, line 145 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.on_file (specs.closing file))⟧ where self = { old = bo
goal close_file-3-requires-clause-apt, line 145 : ⟦specs.Suits self.old.talk.held (specs.closing file)⟧ where self = { old = borrow-close_file-2.new; new = args
```

## web_drips

source: `6bcaf778c5a779c8`

```
error: expected type `LIMIT-value {𝓁} ≡ time_limit`, but this has type `LIMIT-value {𝓁} ≡ LIMIT-value {𝓁}`
```

## web_hangs_up

source: `7a4a1ea03d1890c8`

```
error: `needs.converse-returns-then-not-stays-goal`: module `Rattle.web_hangs_up.crate.needs` has no `converse-returns-then-not-stays-goal` that can be named fr
error: record `needs.converse-known-24` has no field `if-not-stays`
error: `converse` has goals that its tactic doesn't prove
goal returns-then-stays, line 71 : (converse-clauses args.stream).ensures match.stream
```

## web_head_with_body

source: `d9554d8fee4d4dd6`

```
error: computed as far as they go, the two types differ only where one has `known.args.with_body` (expected) and the other has `true` (found)
```

## web_hides_file_error

source: `30f63a1746ca3fe1`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-count-eq0, line 139 : (fetch-clauses args.stream args.name args.contents).ensures (option-Option-make-Some ℕ loop-count.count)
```

## web_ignores_file

source: `d8b82bfc19f65b61`

```
error: as printed, the two types differ only where one has `file_response known.args.stays known.args.request.now known.args.name.now known.args.with_body (foun
```

## web_ignores_rest

source: `c4d3fede5a22fa37`

```
error: as printed, the two types first differ where one has `known.split_at.result.0.now` (expected), right after `persists`, and the other has `known.split_at-
error: as printed, the two types first differ where one has `way.split_at.result.0.now` (expected), right after `persists`, and the other has `way.split_at-requ
error: `converse` has goals that its tactic doesn't prove
goal send_file-requires-clause-stays, line 63 : ⟦stays ≡ true → specs.persists request.now ≡ true⟧ where stays = persists-stays.result, request = split_at-reque
```

## web_impatient

source: `9c662a97baa76529`

```
error: record `needs.receive-known-6` has no field `if-size-lt4096`
error: record `needs.receive-known-19` has no field `if-size-lt4096`
error: `receive` has goals that its tactic doesn't prove
goal returns, line 95 : (receive-clauses args.stream args.place).ensures (Received-make-Whole loop-size.size)
```

## web_keeps_talking

source: `e638fb3f0126751d`

```
error: as printed, the two types first differ where one has `false` (expected), right after `respond`, and the other has `known.persists-stays.result` (found)
error: as printed, the two types first differ where one has `false` (expected), right after `respond`, and the other has `way.persists-stays.result` (found)
```

## web_leaks_file

source: `0013f04f6f2259a8`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns, line 144 : (fetch-clauses args.stream args.name args.contents).ensures (option-Option-make-Some ℕ loop-count.count)
```

## web_leaks_on_end

source: `26cc5b21b1535b9e`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-count-eq0, line 138 : (fetch-clauses args.stream args.name args.contents).ensures if-is_failed-then-count-eq0.value
```

## web_misplaces

source: `f76e02ca94aabb99`

```
error: expected type `known.split_at-then-not-is_ready.result.0.now ≡ ?2 this_target known`
```

## web_other_descriptor

source: `5ae1e8519dae06df`

```
error: `fetch` has goals that its tactic doesn't prove
goal load-requires-clause-apt, line 136 : ⟦specs.Suits self.old.talk.held (specs.loading file size)⟧ where self = { old = loop-count.stream; new = borrow-load.n
```

## web_pretends_whole

source: `c3e28157020f6bb5`

```
error: computed as far as they go, the two types are `known.loop-size.size ≤ 4608 × Path (List ℕ) known.args.stream.new.talk.received (known.args.str…[1228 byte
```

## web_repeats_response

source: `cfd9429211f7e105`

```
error: expected type `one.borrow-send.new.id ≡ ?3 this_target known way one`, but this has type `known.borrow-receive.new.id ≡ known.args.stream.id`
error: `converse` has goals that its tactic doesn't prove
goal send-in-None-requires-clause-allowed, line 66 : ⟦specs.MayAnswer stream.old.talk response.now⟧ where stream = { old = borrow-send.new; new = borrow-send-in
```

## web_skips

source: `d8e984198cf04539`

```
error: as printed, the two types first differ where one has `known.await-count.result.count` (expected), right after `take (known.loop-start.start +`, and the o
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## web_trusts_short_read

source: `cff010f17cc6add2`

```
error: `fetch` has goals that its tactic doesn't prove
goal close_file-requires-clause-allowed, line 138 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.on_file (specs.closing file))⟧ where self = { old = borr
goal returns-then-count-lt512, line 139 : (fetch-clauses args.stream args.name args.contents).ensures if-is_failed-then-count-lt512.value
```

## web_waits_long

source: `2fa5a61fa458dba7`

```
error: expected type `LIMIT-value {𝓁} ≡ time_limit`, but this has type `LIMIT-value {𝓁} ≡ LIMIT-value {𝓁}`
```

## web_wrong_file

source: `57903d181c3ec17c`

```
error: as printed, the two types differ only where one has `104 ∷ 101 ∷ 108 ∷ 108 ∷ 111 ∷ 46 ∷ 104 ∷ 116 ∷ 109 ∷ 108 ∷ [] ≡ ?6 this_target known`
error: `fetch` has goals that its tactic doesn't prove
goal open_file-requires-clause-allowed, line 129 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.on_file (specs.opening path.now))⟧ where self = { old = a
goal returns-then-is_failed, line 131 : (fetch-clauses args.stream args.name args.contents).ensures (option-Option-make-None ℕ)
goal loop-count-init, line 134 : fetch.loop-count { this-call = this-call; args = args; stream = { old = borrow-open_file.new; new = args.stream.new; }; name = 
```

## web_wrong_request

source: `ecf3f90a663841ca`

```
error: as printed, the two types first differ where one has `(empty_list {𝓁, 0} {A = ℕ})` (expected), right after `respond known.persists-stays.result`
error: as printed, the two types first differ where one has `(empty_list {𝓁, 0} {A = ℕ})` (expected), right after `respond way.persists-stays.result`
```
