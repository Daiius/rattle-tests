# 壊した版の検査結果

check.sh が書き出す（手で直さない）。

## driver_carries_over

source: `65512c4d2ef8a12d`、Rattle: `570fd8496`

```
error: as printed, the two types first differ where one has `known.args.now` (expected), at the start, and the other has `cond true known.in-Some.field-0.1 know
```

## driver_claims_all

source: `ff36221127ae3954`、Rattle: `570fd8496`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 523 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand args.now match-write.value
```

## driver_closes_stream

source: `a324c2232762d325`、Rattle: `570fd8496`

```
error: computed as far as they go, the two types differ only where one has `known.args.errand.file` (expected) and the other has `0` (found)
error: `handle` has goals that its tactic doesn't prove
goal close-always, line 555 : AtEveryEvent (λ now. os-linux-close-io-always-as-written { } io.old now this-call 0) (λ now. handle-io-always-as-written { } io.ol
```

## driver_confuses_again

source: `6c05939d0b488372`、Rattle: `570fd8496`

```
error: `perform` has goals that its tactic doesn't prove
goal returns-then-is_read, line 514 : perform-io-ensures-as-written { } io.old read.io (at_return this-call) args.descriptor args.errand args.now match-read.val
```

## driver_cuts_early

source: `ddf65eeb085caeea`、Rattle: `570fd8496`

```
error: `is_past` has goals that its tactic doesn't prove
goal returns, line 385 : ⟦result ≡ specs.is_late limit since now⟧ where limit = args.limit, since = args.since, now = args.now, result = after-if-now-since.valu
```

## driver_follows_symlinks

source: `1d595165e12fe7fa`、Rattle: `570fd8496`

```
error: as printed, the two types first differ where one has `4294967196` (expected), right after `request "openat2" (`, and the other has `AT_FDCWD` (found)
error: `handle` has goals that its tactic doesn't prove
goal openat2-answer-always, line 541 : AtEveryEvent (λ now. os-linux-openat2-io-always-as-written { } io.old now this-call 4294967196 split_at.result.0 { now = 
goal returns-then-answer-lt0, line 543 : handle-io-ensures-as-written { } io.old openat2-answer.io (at_return this-call) args.errand { bytes = replicate 512 0; 
```

## driver_forgets_start

source: `615129c1482fa853`、Rattle: `570fd8496`

```
error: `record {branch : Either {𝓁, 0, 0} record {in-Each : record {field-0 : ℕ; is : Equal {𝓁} Limit-Value known.args.errand.limit (Limit-make-Each {𝓁} field-0
```

## driver_forgets_taking

source: `a862cf81c17d75e6`、Rattle: `570fd8496`

```
error: `impl-Driver-R-take-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 240 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Asked in-Asked.field-0; tol
```

## driver_hides_failure

source: `0592e578491259a8`、Rattle: `570fd8496`

```
error: `perform` has goals that its tactic doesn't prove
goal returns, line 523 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand args.now match-write.value
```

## driver_hides_late

source: `21dae3b654d6ebae`、Rattle: `570fd8496`

```
error: computed as far as they go, the two types differ only where one has `false` (expected) and the other has `true` (found), in 9 places
error: as printed, the two sides first differ where one has `true` (left), right after `… record {bytes = replicate {A = ℕ} 512 0; count = 0; is_late =`, and th
```

## driver_hides_open

source: `7f6f27f6c0774268`、Rattle: `570fd8496`

```
error: `handle` has goals that its tactic doesn't prove
goal returns-then-answer-lt0, line 543 : handle-io-ensures-as-written { } io.old openat2-answer.io (at_return this-call) args.errand { bytes = replicate 512 0; 
```

## driver_hides_read_error

source: `1d51afc50c035d77`、Rattle: `570fd8496`

```
error: as printed, the two types first differ where one has `(worked 0 [])` (expected), right after `settled (filed (loading known.args.errand.file known.args.e
```

## driver_hides_time

source: `18c014f0c002f3c2`、Rattle: `570fd8496`

```
error: as printed, the two types differ only where one has `known.args.now` (expected), right after `Gave (order_of known.in-Some.field-0)`, and the other has `
```

## driver_keeps_answer

source: `877ddc5d8f3c39e2`、Rattle: `570fd8496`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 216 : Mailbox-invariant-as-written generics.R.Value { R-Rule = generics.R-Rule; } { phase = Phase-make-Done in-Done.field-0; told 
```

## driver_keeps_start

source: `133560b093a7c5de`、Rattle: `570fd8496`

```
error: `carry` has goals that its tactic doesn't prove
goal returns, line 361 : ⟦result ≡ specs.carried (specs.reading limit) since now⟧ where limit = args.limit, since = args.since, now = args.now, result = args.si
```

## driver_loses_errand

source: `904958b972e82ddf`、Rattle: `570fd8496`

```
error: computed as far as they go, the two values differ only where one has `wait_in ((known.at-invariant_of-self.before.before.before).at-perform-answer-requir
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal invariant_of-self, line 301 : Driver-invariant-Driver-as-written generics.R.Value { R-Rule = generics.R-Rule; } fields_of-self.mailbox fields_of-self.done 
```

## driver_makes_up

source: `b888d3c217a90d5b`、Rattle: `570fd8496`

```
error: `impl-Stream-R-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal returns-else-phase, line 224 : ⟦key : (state.new.told.name ≡ state.old.told.name) × (state.new.done ≡ state.old.done); name : told.new.name ≡ told.old.name
```

## driver_never_late

source: `d07c838f95295573`、Rattle: `570fd8496`

```
error: `is_past` has goals that its tactic doesn't prove
goal returns, line 385 : ⟦result ≡ specs.is_late limit since now⟧ where limit = args.limit, since = args.since, now = args.now, result = false
```

## driver_other_file

source: `80370a2758bcf2fa`、Rattle: `570fd8496`

```
error: as printed, the two types first differ where one has `worked` (expected), right after `settled (filed (opening (take known.args.errand.size known.args.er
```

## driver_resets_start

source: `380d9727db923cb0`、Rattle: `570fd8496`

```
error: `carry` has goals that its tactic doesn't prove
goal returns, line 361 : ⟦result ≡ specs.carried (specs.reading limit) since now⟧ where limit = args.limit, since = args.since, now = args.now, result = args.no
```

## driver_restarts_clock

source: `881d5044c095b34a`、Rattle: `570fd8496`

```
error: computed as far as they go, the two values differ only where one has `known.match-since.since` (found) and the other has `known.args.now` (required)
```

## driver_twice

source: `a812b6f019ccfb65`、Rattle: `570fd8496`

```
error: expected type `known.io.old ++ call ∷ [] ≡ now`, but this has type `known.perform.io ++ call ∷ [] ≡ now`
error: as printed, the two types differ only where one has `known.io.old` (expected), at the start, and the other has `known.perform.io` (found)
error: `impl-Driver-R-work` has goals that its tactic doesn't prove
goal perform-always, line 295 : AtEveryEvent (λ now. perform-io-always-as-written { } io.old now this-call args.descriptor in-Some.field-0 args.now) (λ now. imp
```

## driver_waits_for_file

source: `2e4a6f83d80c88d0`、Rattle: `570fd8496`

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

source: `6dfeef45475d4ea7`、Rattle: `570fd8496`

```
error: `perform` has goals that its tactic doesn't prove
goal write-always, line 521 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call args.descriptor split_at-wanted.result.0) (λ now. perf
goal returns, line 524 : perform-io-ensures-as-written { } io.old write.io (at_return this-call) args.descriptor args.errand args.now match-write.value
```

## echo_greets

source: `2a1baf4f556000f8`、Rattle: `570fd8496`

```
error: record `needs.echo-known-2` has no field `loop-start` — the fields that can be named here are `this-call`, `args`, `requires`, `target`, `target-width`, 
error: `echo` has goals that its tactic doesn't prove
goal loop-answer-init, line 36 : echo.loop-answer { this-call = this-call; args = args; opened = args.opened; stream = borrow-write.new; stream-initial = borrow
goal write-2-requires-clause-allowed, line 45 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.writing bytes.now limit)⟧ where self = { old = loop-start.st
```

## echo_hangs_up

source: `f2aa2cb3f5341e57`、Rattle: `570fd8496`

```
error: `needs.echo-loop-answer-preserved-goal`: module `Rattle.echo_hangs_up.crate.needs` has no `echo-loop-answer-preserved-goal` that can be named from here (
error: `echo` has goals that its tactic doesn't prove
goal returns, line 50 : (echo-clauses args.stream args.opened).ensures loop-start.stream
```

## echo_reads_ahead

source: `5c765113026cc69e`、Rattle: `570fd8496`

```
error: expected type `known.borrow-read.new.id ≡ ?0 this_target known`, but this has type `known.loop-answer.stream.id ≡ known.args.stream.id`
error: `echo` has goals that its tactic doesn't prove
goal read-2-requires-clause-allowed, line 37 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.reading limit)⟧ where self = { old = borrow-read.new; new = b
goal loop-start-init, line 43 : echo.loop-start { this-call = this-call; args = args; opened = args.opened; stream = borrow-read-2.new; answer = await-answer.re
```

## echo_repeats

source: `869b007b63e66bc8`、Rattle: `570fd8496`

```
error: as printed, the two types differ only where one has `drop 0 known.split_at-arrived.result.0.now ≡ ?0 this_target known` (expected), right after `known.lo
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `0` (expected), right after `known.loop-start.stream.talk.sent ++ take known.await-count.result.coun
```

## echo_skips

source: `211925a445631fb4`、Rattle: `570fd8496`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `(known.await-count.result.count + 1)` (expected), right after `… known.split_at-arrived.result.0.no
```

## echo_waits_long

source: `4edc07a5418b8bb0`、Rattle: `570fd8496`

```
error: expected type `LIMIT-value {𝓁} ≡ time_limit`, but this has type `LIMIT-value {𝓁} ≡ LIMIT-value {𝓁}`
```

## listening_accepts_blocking

source: `83e06085cbd97edc`、Rattle: `570fd8496`

```
error: computed as far as they go, the two types differ only where one has `524288` (expected) and the other has `526336` (found)
error: `impl-Listening-next` has goals that its tactic doesn't prove
goal returns-then-epoll_ctl_add-eq0, line 184 : impl-Listening-next-io-ensures-as-written generics.F.Value generics.F-Future generics.F-Drop generics.File-ghost
```

## listening_forgets_listener

source: `9dd928cea10b3480`、Rattle: `570fd8496`

```
error: `needs.impl-Listening-turn-epoll_ctl_mod-always-goal`: module `Rattle.listening_forgets_listener.crate.needs` has no `impl-Listening-turn-epoll_ctl_mod-a
error: `impl-Listening-turn` has goals that its tactic doesn't prove
goal epoll_ctl_del-always, line 220 : AtEveryEvent (λ now. os-linux-epoll_ctl_del-io-always-as-written { } io.old now this-call args.self.old.epoll 2 descriptor
```

## listening_forgets_sigterm

source: `30de2c3b044f5cea`、Rattle: `570fd8496`

```
error: expected type `AtEveryEvent {𝓁, 0, 𝓁} (λ now. os-linux-signalfd4-io-always-as-written {𝓁} record {} known.epoll_ctl_add.io now known.this-call 4294967295
```

## listening_keeps_listening

source: `054fcd053da28d19`、Rattle: `570fd8496`

```
error: computed as far as they go, the two types differ only where one has `1` (expected) and the other has `0` (found)
```

## pieces_writes_thrice

source: `3012d848835f295a`、Rattle: `570fd8496`

```
error: `twice` has goals that its tactic doesn't prove
goal write-3-requires-clause-allowed, line 36 : ⟦specs.fs.MayDo allows (file self.old).session (specs.fs.IsWrite (file self.old).descriptor bytes.now)⟧ where se
goal returns, line 36 : (twice-clauses generics.T.Value generics.T-Logged args.file args.one args.two).ensures { }
```

## server_closes_waiting

source: `f40b421c81383f5b`、Rattle: `570fd8496`

```
error: record `needs.impl-Running-R-F-advance-known-17` has no field `work`
error: this tuple has 3 components but its type has 5 (`×` is flat: `(a , b , c)` is one triple)
```

## server_greedy

source: `857aa0c4254e3cae`、Rattle: `570fd8496`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: `impl-Running-R-F-advance` has goals that its tactic doesn't prove
goal returns, line 59 : impl-Running-R-F-advance-io-ensures-as-written generics.R.Value generics.F.Value generics.R-Rule generics.R-Drop generics.F-Future gener
```

## server_hides_pause

source: `b618d6a5037ff917`、Rattle: `570fd8496`

```
error: as printed, the two types differ only where one has `false` (expected), right after `… generics.R-Rule.allows generics.R-Rule.ends) known.args.now known.
```

## server_ignores_late

source: `3aae35743fc3b512`、Rattle: `570fd8496`

```
error: `is_over` has goals that its tactic doesn't prove
goal returns, line 70 : ⟦specs.IsOver result slot.now now⟧ where slot = args.slot, now = args.now, result = false
```

## server_ignores_news

source: `b1c399f489c55bf9`、Rattle: `570fd8496`

```
error: as printed, the two types differ only where one has `false` (expected), right after `get_or (set known.loop-index.ready way.number.result`, and the other
```

## server_leaks

source: `e29cbafe1dc4c928`、Rattle: `570fd8496`

```
error: as printed, the two sides first differ where one has `known.in-Some.field-0.descriptor` (left), right after `Advanced (rule_of generics.R-Rule.allows gen
error: expected type `Visit (rule_of generics.R-Rule.allows generics.R-Rule.ends) listener epoll number 0 (settled known.in-Some.field-0.driver.talk) known.in-S
error: expected type `Taken (rule_of generics.R-Rule.allows generics.R-Rule.ends) known.args.now known.args.is_ready known.advance-after.result.1 (Some (known.i
```

## server_lies_start

source: `fe55f01945ee135f`、Rattle: `570fd8496`

```
error: computed as far as they go, the two types differ only where one has `known.args.now` (expected) and the other has `None` (found)
error: `welcome` has goals that its tactic doesn't prove
goal begin-requires, line 132 : ⟦pre self.now arguments⟧ where self = { now = args.begin.now; }, arguments = (open-stream.result.0, option-Option-make-None ℕ)
```

## server_other_connection

source: `103607db2b06b6ef`、Rattle: `570fd8496`

```
error: as printed, the two types differ only where one has `OwnStep (Continuing generics.R-Rule.allows 1 known.args.now known.loop-used.driver known.loop-used.i
error: as printed, the two types differ only where one has `known.args.self.descriptor` (expected), right after `Continues generics.R-Rule.allows`, and the othe
error: as printed, the two types differ only where one has `1` (expected), right after `Talks generics.R-Rule.allows`, and the other has `known.args.self.descri
```

## server_sleeps_anyway

source: `1812be4b233c2ac6`、Rattle: `570fd8496`

```
error: `is_any` has goals that its tactic doesn't prove
goal returns-then-paused, line 216 : ⟦specs.IsAny result paused.now⟧ where paused = args.paused, result = false
```

## server_wrong_mark

source: `5521ce0b379fc35f`、Rattle: `570fd8496`

```
error: as printed, the two types first differ where one has `After (Greeting (rule_of generics.R-Rule.allows generics.R-Rule.ends) known.in-Some.field-0 known.i
error: as printed, the two types first differ where one has `known.loop-number.number` (expected), right after `… generics.R-Rule.ends) known.in-Some.field-0 kn
```

## server_wrong_start

source: `5ffd2a62e230b40b`、Rattle: `570fd8496`

```
error: as printed, the two types first differ where one has `settled` (expected), right after `… known.args.listener known.args.epoll known.args.number known.de
error: `welcome` has goals that its tactic doesn't prove
goal begin-requires, line 132 : ⟦pre self.now arguments⟧ where self = { now = args.begin.now; }, arguments = (open-stream.result.0, args.now)
```

## server_wrong_time

source: `1ffc979bb000a7c0`、Rattle: `570fd8496`

```
error: as printed, the two types first differ where one has `After (Taking (rule_of generics.R-Rule.allows generics.R-Rule.ends) (option-Option-make-None {𝓁} ℕ)
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `After (Taken (rule_of generics.R-Rule.allows gen
```

## tasks_advances_twice

source: `f4bd47236bb9b56f`、Rattle: `570fd8496`

```
error: as printed, the two types differ only where one has `known.poll.result` (expected), right after `(elim`, and the other has `known.poll-2.result` (found)
error: `impl-Tasks-F-advance` has goals that its tactic doesn't prove
goal poll-2-allowed, line 62 : (future-Future-poll-panics_only_if generics.F.Value ⊤ generics.F-Future this-call as_mut-2.result { old = borrow-poll.new; new = 
goal drop-running-allowed, line 67 : (⟦T-Drop.drop-allows this-call self panic⟧ where self = borrow-as_mut-2.new) → (⟦⊥⟧)
```

## tasks_keeps_finished

source: `f9ff675cb61c51ea`、Rattle: `570fd8496`

```
error: expected type `AllGoing generics.F-Future generics.F-Drop (set (set known.args.self.old.slots known.args.number known.borrow-take.new) known.args.number 
error: `impl-Tasks-F-advance` has goals that its tactic doesn't prove
goal drop-self-slots-allowed-2, line 65 : (option-Option-impl-Drop-drop-panics_only_if (pin-PinBox-Value generics.F.Value) (pin-impl-Drop-for-PinBox-T-members g
```

## web_any_path

source: `19ae9aa1876833c0`、Rattle: `570fd8496`

```
error: expected type `is_string (known.args.name.now ++ 0 ∷ []) ≡ ?1 this_target known`, but this has type `is_string (path_of known.args.name.now) ≡ true`
error: `fetch` has goals that its tactic doesn't prove
goal open_file-requires-clause-allowed, line 150 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.on_file (specs.opening path.now))⟧ where self = { old = a
goal returns-then-is_failed, line 152 : (fetch-clauses args.stream args.name args.contents).ensures (option-Option-make-None ℕ)
goal loop-count-init, line 155 : fetch.loop-count { this-call = this-call; args = args; stream = { old = borrow-open_file.new; new = args.stream.new; }; name = 
```

## web_closes_twice

source: `1dfac6ebde58143e`、Rattle: `570fd8496`

```
error: `fetch` has goals that its tactic doesn't prove
goal close_file-3-requires-clause-allowed, line 166 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.on_file (specs.closing file))⟧ where self = { old = bo
goal close_file-3-requires-clause-apt, line 166 : ⟦specs.Suits self.old.talk.held (specs.closing file)⟧ where self = { old = borrow-close_file-2.new; new = args
```

## web_drips

source: `583c4337a63ea8f6`、Rattle: `570fd8496`

```
error: as printed, the two types differ only where one has `LIMIT-value {𝓁}` (expected), at the start, and the other has `time_limit` (found)
error: expected type `LIMIT-value {𝓁} ≡ time_limit`, but this has type `LIMIT-value {𝓁} ≡ LIMIT-value {𝓁}`
```

## web_forgets_age

source: `17bb8e7c1f65714a`、Rattle: `570fd8496`

```
error: as printed, the two types first differ where one has `way.in-Whole.field-1` (expected), right after `is_late lifetime known.args.opened`, and the other h
```

## web_hangs_up

source: `a4475bf96050a5f0`、Rattle: `570fd8496`

```
error: `needs.converse-returns-then-not-stays-goal`: module `Rattle.web_hangs_up.crate.needs` has no `converse-returns-then-not-stays-goal` that can be named fr
error: record `needs.converse-known-26` has no field `if-not-stays`
error: `converse` has goals that its tactic doesn't prove
goal returns-then-stays, line 78 : (converse-clauses args.stream args.opened).ensures match.stream
```

## web_head_with_body

source: `f3bcb9ad917ae717`、Rattle: `570fd8496`

```
error: computed as far as they go, the two types differ only where one has `known.args.with_body` (expected) and the other has `true` (found)
```

## web_hides_file_error

source: `518d293a57db1050`、Rattle: `570fd8496`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-count-eq0, line 160 : (fetch-clauses args.stream args.name args.contents).ensures (option-Option-make-Some ℕ loop-count.count)
```

## web_ignores_file

source: `1fcf4994fa8ddf95`、Rattle: `570fd8496`

```
error: as printed, the two types differ only where one has `file_response known.args.stays known.args.request.now known.args.name.now known.args.with_body (foun
```

## web_ignores_rest

source: `8a5388cb3a050c3d`、Rattle: `570fd8496`

```
error: record `needs.converse-known-21` has no field `split_at`
error: expected type `persists known.split_at-request.result.0.now ≡ ?1 this_target known yes`, but this has type `persists known.split_at.result.0.now ≡ true`
error: as printed, the two types first differ where one has `way.split_at-request.result.0.now` (expected), right after `persists`, and the other has `way.split
error: `converse` has goals that its tactic doesn't prove
goal send_file-requires-clause-stays, line 70 : ⟦stays ≡ true → specs.persists request.now ≡ true⟧ where stays = may_stay-stays.result, request = split_at-reque
```

## web_impatient

source: `c7267d6476e3762c`、Rattle: `570fd8496`

```
error: record `needs.receive-known-7` has no field `if-size-lt4096`
error: record `needs.receive-known-20` has no field `if-size-lt4096`
error: `receive` has goals that its tactic doesn't prove
goal returns, line 114 : (receive-clauses args.stream args.place).ensures (Received-make-Whole loop-size.size loop-size.heard)
```

## web_keeps_talking

source: `d1ac550d86fbfb05`、Rattle: `570fd8496`

```
error: as printed, the two types first differ where one has `false` (expected), right after `respond`, and the other has `known.may_stay-stays.result` (found)
error: as printed, the two types first differ where one has `false` (expected), right after `respond`, and the other has `way.may_stay-stays.result` (found)
```

## web_late_with_body

source: `fc0270a62230eec2`、Rattle: `570fd8496`

```
error: as printed, the two types differ only where one has `known.in-Late.field-0` (expected), right after `known.late_answer.result.now ≡ late_answer (take`, a
error: as printed, the two types differ only where one has `way.in-Late.field-0` (expected), right after `way.late_answer.result.now ≡ late_answer (take`, and t
```

## web_leaks_file

source: `74bb6e9e25d6351c`、Rattle: `570fd8496`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns, line 165 : (fetch-clauses args.stream args.name args.contents).ensures (option-Option-make-Some ℕ loop-count.count)
```

## web_leaks_on_end

source: `188f66ecc362cf98`、Rattle: `570fd8496`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-count-eq0, line 159 : (fetch-clauses args.stream args.name args.contents).ensures if-is_failed-then-count-eq0.value
```

## web_miscounts

source: `2440442f2b18e4e7`、Rattle: `570fd8496`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## web_misplaces

source: `d151896b3ff5b67f`、Rattle: `570fd8496`

```
error: expected type `known.split_at-then-not-is_ready.result.0.now ≡ ?2 this_target known`
```

## web_mixes_limits

source: `854b937c7e67a9c7`、Rattle: `570fd8496`

```
error: as printed, the two types differ only where one has `IDLE-value {𝓁}` (expected), at the start, and the other has `time_limit` (found)
error: `idle_limit` ≟ `LIMIT-value {𝓁} ⦃this_target = this_target⦄`: does not hold (this comparison, made at this position, had to wait for a metavariable; it f
```

## web_never_enough

source: `f7c0c19a6a3aa2db`、Rattle: `570fd8496`

```
error: `may_stay` has goals that its tactic doesn't prove
goal returns, line 89 : ⟦result ≡ true → specs.MayStay request.now served opened heard⟧ where request = args.request, served = args.served, opened = args.opened
```

## web_never_old

source: `4b22ba567e46cc63`、Rattle: `570fd8496`

```
error: `may_stay` has goals that its tactic doesn't prove
goal returns, line 89 : ⟦result ≡ true → specs.MayStay request.now served opened heard⟧ where request = args.request, served = args.served, opened = args.opened
```

## web_other_descriptor

source: `dec1f40610e3112c`、Rattle: `570fd8496`

```
error: `fetch` has goals that its tactic doesn't prove
goal load-requires-clause-apt, line 157 : ⟦specs.Suits self.old.talk.held (specs.loading file size)⟧ where self = { old = loop-count.stream; new = borrow-load.n
```

## web_pretends_whole

source: `f75d3716eeb9b983`、Rattle: `570fd8496`

```
error: computed as far as they go, the two types are `Path (Option ℕ) known.args.stream.new.talk.heard known.loop-size.heard × Path Bool known.args.str…[1418 by
```

## web_repeats_response

source: `fbc90d4a84f0630b`、Rattle: `570fd8496`

```
error: expected type `one.borrow-send.new.id ≡ ?5 this_target known way one`, but this has type `known.borrow-receive.new.id ≡ known.args.stream.id`
error: as printed, the two types differ only where one has `known.borrow-receive.new.talk` (expected), right after `Steady one.await-is_sent-in-None.result`, an
error: `converse` has goals that its tactic doesn't prove
goal send-in-None-requires-clause-allowed, line 73 : ⟦specs.MayAnswer stream.old.talk response.now⟧ where stream = { old = borrow-send.new; new = borrow-send-in
```

## web_shares_time

source: `dd7a3ba940287166`、Rattle: `570fd8496`

```
error: computed as far as they go, the two sides are `Each 10` (left) and `Total 10` (right)
```

## web_skips

source: `dc03e51804101871`、Rattle: `570fd8496`

```
error: as printed, the two types first differ where one has `known.await-count.result.count` (expected), right after `take (known.loop-start.start +`, and the o
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## web_trusts_short_read

source: `f98b46eab5141612`、Rattle: `570fd8496`

```
error: `fetch` has goals that its tactic doesn't prove
goal close_file-requires-clause-allowed, line 159 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.on_file (specs.closing file))⟧ where self = { old = borr
goal returns-then-count-lt512, line 160 : (fetch-clauses args.stream args.name args.contents).ensures if-is_failed-then-count-lt512.value
```

## web_waits_idle

source: `198148654c3ff10c`、Rattle: `570fd8496`

```
error: computed as far as they go, the two sides are `Each 10` (left) and `Each 3600` (right)
```

## web_waits_long

source: `bd28d08acd742fc1`、Rattle: `570fd8496`

```
error: as printed, the two types differ only where one has `LIMIT-value {𝓁}` (expected), at the start, and the other has `time_limit` (found)
error: expected type `LIMIT-value {𝓁} ≡ time_limit`, but this has type `LIMIT-value {𝓁} ≡ LIMIT-value {𝓁}`
```

## web_wrong_file

source: `838f1780edb205e6`、Rattle: `570fd8496`

```
error: as printed, the two types differ only where one has `104 ∷ 101 ∷ 108 ∷ 108 ∷ 111 ∷ 46 ∷ 104 ∷ 116 ∷ 109 ∷ 108 ∷ [] ≡ ?6 this_target known`
error: `fetch` has goals that its tactic doesn't prove
goal open_file-requires-clause-allowed, line 150 : ⟦R-Rule.allows (specs.settled self.old.talk) (specs.on_file (specs.opening path.now))⟧ where self = { old = a
goal returns-then-is_failed, line 152 : (fetch-clauses args.stream args.name args.contents).ensures (option-Option-make-None ℕ)
goal loop-count-init, line 155 : fetch.loop-count { this-call = this-call; args = args; stream = { old = borrow-open_file.new; new = args.stream.new; }; name = 
```

## web_wrong_request

source: `dc9dabd23e9c8d82`、Rattle: `570fd8496`

```
error: as printed, the two types first differ where one has `(empty_list {𝓁, 0} {A = ℕ})` (expected), right after `respond known.may_stay-stays.result`
error: as printed, the two types first differ where one has `(empty_list {𝓁, 0} {A = ℕ})` (expected), right after `respond way.may_stay-stays.result`
```
