# 壊した版の検査結果

check.sh が書き出す（手で直さない）。

## answers_any_method

source: `97a25df7117c0e0c`、Rattle: `f3536f265`

```
error: `for_get` has goals that its tactic doesn't prove
goal returns, line 63 : ⟦result.now ≡ specs.for_get stays method.now page.now⟧ where stays = args.stays, method = args.method, page = args.page, result = if-len
```

## answers_any_name

source: `b7d80ff6919e0784`、Rattle: `f3536f265`

```
error: `named` has goals that its tactic doesn't prove
goal returns, line 177 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.named path.now with_body⟧ where path = args.path, with_body = ar
```

## answers_cuts_at_percent

source: `a26c125ca21e795b`、Rattle: `f3536f265`

```
error: record `needs.decoded-known-20` has no field `split_at` (did you mean `split_at-2`?)
error: `decoded` has goals that its tactic doesn't prove
goal returns-else-unescape, line 139 : ⟦result.now ≡ specs.decoded path.now⟧ where path = args.path, result = split_at.result.0
```

## answers_cuts_large_file

source: `04dd13a9cfe53098`、Rattle: `f3536f265`

```
error: `file_response` has goals that its tactic doesn't prove
goal returns, line 233 : ⟦result.now ≡ specs.file_response stays input.now name.now with_body (specs.found_in found contents.now)⟧ where stays = args.stays, inp
```

## answers_early

source: `86040bee3c423d08`、Rattle: `f3536f265`

```
error: `has_end` has goals that its tactic doesn't prove
goal returns-then-starts_with, line 25 : ⟦result ≡ specs.has_end input.now⟧ where input = args.input, result = true
```

## answers_eats_two

source: `650ea533c3582fd7`、Rattle: `f3536f265`

```
error: as printed, the two types differ only where one has `2` (expected), right after `decode known.loop-rest.rest.now ≡ put way.in-Some.field-0 (decode (drop`
```

## answers_file_for_post

source: `a8e5020945cb9948`、Rattle: `f3536f265`

```
error: `wanted` has goals that its tactic doesn't prove
goal returns, line 200 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.wanted input.now⟧ where input = args.input, result = after-if-si
```

## answers_file_head_body

source: `20cfe08b548c82b8`、Rattle: `f3536f265`

```
error: `wanted` has goals that its tactic doesn't prove
goal returns, line 200 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.wanted input.now⟧ where input = args.input, result = after-if-si
```

## answers_forgets_high

source: `ffb08b2c70410504`、Rattle: `f3536f265`

```
error: `unescape` has goals that its tactic doesn't prove
goal returns, line 124 : ⟦specs.Unescapes rest.now result⟧ where rest = args.rest, result = option-Option-make-Some ℕ (in-Some.field-0 + in-Some-digit.field-0)
```

## answers_forgets_to_say

source: `478d3804cc01a7f2`、Rattle: `f3536f265`

```
error: `route` has goals that its tactic doesn't prove
goal returns, line 78 : ⟦result.now ≡ specs.route stays method.now path.now⟧ where stays = args.stays, method = args.method, path = args.path, result = if-same.
```

## answers_head_cut_short

source: `5a30a9638103d887`、Rattle: `f3536f265`

```
error: as printed, the two types differ only where one has `2` (expected), right after `take (known.loop-count.count +`, and the other has `4` (found)
```

## answers_head_with_body

source: `665cae177c49f5ed`、Rattle: `f3536f265`

```
error: `reply` has goals that its tactic doesn't prove
goal returns, line 92 : ⟦result.now ≡ specs.reply stays size method.now path.now⟧ where stays = args.stays, size = args.size, method = args.method, path = args.
```

## answers_hides_health

source: `7c70b02d68bab39b`、Rattle: `f3536f265`

```
error: `wanted` has goals that its tactic doesn't prove
goal returns, line 200 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.wanted input.now⟧ where input = args.input, result = if-size-gt4
```

## answers_ignores_body

source: `6fe83278e34145eb`、Rattle: `f3536f265`

```
error: `is_ready` has goals that its tactic doesn't prove
goal returns, line 246 : ⟦result ≡ specs.is_ready input.now⟧ where input = args.input, result = true
```

## answers_keeps_query

source: `7a4d96c62a079327`、Rattle: `f3536f265`

```
error: `respond` has goals that its tactic doesn't prove
goal returns, line 166 : ⟦result.now ≡ specs.respond stays input.now⟧ where stays = args.stays, input = args.input, result = match-parse.value-2
```

## answers_no_limit

source: `fd55fb8899845512`、Rattle: `f3536f265`

```
error: `full_reply` has goals that its tactic doesn't prove
goal returns, line 85 : ⟦result.now ≡ specs.full_reply stays size method.now path.now⟧ where stays = args.stays, size = args.size, method = args.method, path = 
```

## answers_raw_path

source: `e374343bbbabdb9d`、Rattle: `f3536f265`

```
error: `respond` has goals that its tactic doesn't prove
goal returns, line 166 : ⟦result.now ≡ specs.respond stays input.now⟧ where stays = args.stays, input = args.input, result = match-parse.value-2
```

## answers_stays_anyway

source: `37613c62b8f4ada3`、Rattle: `f3536f265`

```
error: `persists` has goals that its tactic doesn't prove
goal returns, line 259 : ⟦result ≡ specs.persists input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_stays_with_rest

source: `8819b180aa4b028a`、Rattle: `f3536f265`

```
error: `persists` has goals that its tactic doesn't prove
goal returns, line 259 : ⟦result ≡ specs.persists input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_waits_for_large

source: `2b61c092db9139fd`、Rattle: `f3536f265`

```
error: `is_ready` has goals that its tactic doesn't prove
goal returns, line 246 : ⟦result ≡ specs.is_ready input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_whole_buffer

source: `a4e2a4bc5ec31c8b`、Rattle: `f3536f265`

```
error: `file_response` has goals that its tactic doesn't prove
goal returns, line 233 : ⟦result.now ≡ specs.file_response stays input.now name.now with_body (specs.found_in found contents.now)⟧ where stays = args.stays, inp
```

## answers_wrong_hex

source: `463a748e595b40fd`、Rattle: `f3536f265`

```
error: `digit` has goals that its tactic doesn't prove
goal returns, line 108 : ⟦result ≡ specs.digit byte⟧ where byte = args.byte, result = after-if-byte.value
goal returns-clause-small, line 108 : ⟦(it : ℕ) → result ≡ Some it → it < 16⟧ where result = after-if-byte.value
```

## clock_long_time_limit

source: `995fc6bf1f90f11d`、Rattle: `f3536f265`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 36 : ⟦result ≡ specs.is_late started now⟧ where started = args.started, now = args.now, result = after-if-now-started.value
```

## clock_trusts_broken_clock

source: `56dab6f344d07ccd`、Rattle: `f3536f265`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns-else-now, line 34 : ⟦result ≡ specs.is_late started now⟧ where started = args.started, now = args.now, result = false
```

## clock_wall_clock

source: `fd62e0d5838f8727`、Rattle: `f3536f265`

```
error: `seconds` has goals that its tactic doesn't prove
goal clock_gettime-answer-always, line 18 : AtEveryEvent (λ now. os-linux-clock_gettime-io-always-as-written { } io.old now this-call 0 { old = replicate 16 0; 
goal returns-then-answer-ne0, line 20 : seconds-io-ensures-as-written { } io.old clock_gettime-answer.io (at_return this-call) (option-Option-make-None ℕ)
goal returns, line 23 : seconds-io-ensures-as-written { } io.old clock_gettime-answer.io (at_return this-call) (option-Option-make-Some ℕ from_le_bytes.result)
```

## connection_answers_unasked

source: `238f09c2e90dbb49`、Rattle: `f3536f265`

```
error: expected type `known.args.self.old.served ≤ 0`, but this has type `known.args.self.old.count ≤ 0` — `omega` may prove what is wanted; `omega h` also read
error: expected type `0 < known.args.self.old.served`, but this has type `0 < known.args.self.old.count` — `omega` may prove what is wanted; `omega h` also read
```

## connection_closes_when_blocked

source: `02b3403d647446ef`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ, and at least one is too long to quote (over 4096 bytes)
error: this λ is checked against `Unit {0}`, which is not a function or extension (path) type
```

## connection_endless_requests

source: `4f372f6603809ef4`、Rattle: `f3536f265`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## connection_forgets_served

source: `306f4c6a26699132`、Rattle: `f3536f265`

```
error: `needs.impl-Connection-drive-overflow_add-served-goal`: module `Rattle.connection_forgets_served.crate.needs` has no `impl-Connection-drive-overflow_add-
error: as printed, the two types first differ where one has `(known.if-sending.self.served + 1)` (expected), right after `Round`, and the other has `known.if-se
error: as printed, the two types agree until one ends (found), and the other goes on with `+ 1` (expected)
```

## connection_keeps_not_trying

source: `b446361df2ceefd5`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `known.args.ready` (expected) and the other has `true` (found), in 2 places
```

## connection_keeps_old_clock

source: `37a3d02ab02cca73`、Rattle: `f3536f265`

```
error: `impl-Connection-reply` has goals that its tactic doesn't prove
goal returns, line 129 : impl-Connection-reply-io-ensures-as-written { } io.old io.old (at_return this-call) args.self args.size args.stays { }
```

## connection_keeps_old_count

source: `25c317051e4d3c23`、Rattle: `f3536f265`

```
error: `omega`: the goal does not follow from what it read. All of that holds, and the goal fails, at `known.args.self.old.count` = 4096. It read 8 hypotheses a
error: as printed, the two types differ only where one has `(take known.args.self.old.count known.args.self.old.input)` (expected), right after `Transfers known
error: as printed, the two types differ only where one has `false` (expected), right after `is_ready (take known.args.self.old.count known.args.self.old.input) 
```

## connection_logs_error_as_whole

source: `40bc8e8aeab77670`、Rattle: `f3536f265`

```
error: as printed, the two types differ only where one has `known.note-then-is_late.io` (expected), right after `known.io.old ++ known.seconds-now.ensures.io.0 
error: `impl-Connection-send` has goals that its tactic doesn't prove
goal note-then-is_late-always, line 194 : AtEveryEvent (λ now. impl-Connection-note-io-always-as-written { } seconds-now.io now this-call { now = args.self.old;
```

## connection_logs_nothing_asked

source: `3c233f79e35727ee`、Rattle: `f3536f265`

```
error: `impl-Connection-reply` has goals that its tactic doesn't prove
goal returns, line 130 : impl-Connection-reply-io-ensures-as-written { } io.old seconds-started.io (at_return this-call) args.self args.size args.stays { }
```

## connection_logs_to_client

source: `12a5d443307a53f9`、Rattle: `f3536f265`

```
error: `impl-Connection-note` has goals that its tactic doesn't prove
goal write-always, line 177 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call args.self.now.descriptor split_at.result.0) (λ now. im
goal returns, line 177 : impl-Connection-note-io-ensures-as-written { } io.old write.io (at_return this-call) args.self { }
```

## connection_logs_too_little

source: `7b64761e41a1a912`、Rattle: `f3536f265`

```
error: `impl-Connection-note` has goals that its tactic doesn't prove
goal write-always, line 177 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call 1 split_at.result.0) (λ now. impl-Connection-note-io-a
goal returns, line 177 : impl-Connection-note-io-ensures-as-written { } io.old write.io (at_return this-call) args.self { }
```

## connection_logs_twice

source: `f05f9f5835e05075`、Rattle: `f3536f265`

```
error: as printed, the two types differ only where one has `known.note-then-count-size.io` (expected), right after `known.io.old ++ known.note.ensures.io.0 ∷ []
error: `impl-Connection-send` has goals that its tactic doesn't prove
goal note-then-count-size-always, line 190 : AtEveryEvent (λ now. impl-Connection-note-io-always-as-written { } note.io now this-call { now = args.self.old; }) 
```

## connection_never_yields

source: `6a63b90fecb892db`、Rattle: `f3536f265`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## connection_no_time_limit

source: `db6e154f24c823db`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.args.self.old.started`, and the ot
```

## connection_reports_wait_as_over

source: `41eb127654af805b`、Rattle: `f3536f265`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
error: expected type `Driven known.args.ready known.args.self.old known.args.self.new known.after-if-crowded.value (transport {A = After (Moves known.args.ready
```

## connection_send_gives_up

source: `f290388fa5fead7f`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ, and at least one is too long to quote (over 4096 bytes)
```

## connection_send_no_time_limit

source: `507030f6607a83e2`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.args.self.old.started`, and the ot
```

## connection_sends_from_start

source: `96ff81dbebbfca70`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `0` (expected), right after `drop`, and the other has `known.args.self.old.count` (found)
```

## connection_sends_whole_page

source: `ff033e8dd5606e9f`、Rattle: `f3536f265`

```
error: `impl-Connection-reply` has goals that its tactic doesn't prove
goal returns, line 130 : impl-Connection-reply-io-ensures-as-written { } io.old seconds-started.io (at_return this-call) args.self args.size args.stays { }
```

## connection_stays_anyway

source: `b40787580ecb778a`、Rattle: `f3536f265`

```
error: expected type `persists known.split_at-input.result.0.now ≡ ?1 this_target known way`, but this has type `true ≡ true`
error: expected type `persists known.split_at-input.result.0.now ≡ ?1 this_target known arm way`, but this has type `true ≡ true`
```

## connection_swaps_done

source: `88a6e8e24641e4fe`、Rattle: `f3536f265`

```
error: this tuple has 3 components but its type has 2 (if a component of the type is itself a product, it is written as a tuple inside the tuple: `(a , (b , c))
error: expected type `Unit {0}`, but this has type `known.args.self.old.served < 99` — one side (expected) is shown computed, as a hole's goal is
```

## connection_waits_after_end

source: `8dfe74d18233166e`、Rattle: `f3536f265`

```
error: a tuple is checked against `Pausing known.args.self.new (calls ++ known.seconds-now.ensures.io.0 ∷ known.read.ensures.io.0.call ∷ [])`, which is not a `×
error: expected type `Tried known.args.ready known.args.self.old.served known.args.self.old.descriptor (Step-make-Wait {𝓁}) (known.seconds-now.ensures.io.0 ∷ kn
```

## connection_waits_after_error

source: `c0f0d23567b09f69`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ, and at least one is too long to quote (over 4096 bytes)
error: this λ is checked against `Unit {0}`, which is not a function or extension (path) type
```

## connection_waits_before_writing

source: `a65d6bcdf9bccd46`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `Pausing` (expected), at the start, and the other has `Holds` (found)
error: expected type `Tried known.args.ready known.args.self.old.served known.args.self.old.descriptor (Step-make-Wait {𝓁}) (known.seconds-now.ensures.io.0 ∷ kn
```

## connection_yields_busy

source: `abad9280289dbd7b`、Rattle: `f3536f265`

```
error: `impl-Connection-is_idle` has goals that its tactic doesn't prove
goal returns, line 213 : ⟦result ≡ specs.is_idle self.now⟧ where self = args.self, result = after-if-count-eq0.value
```

## early_reply

source: `2605e4b0e5927325`、Rattle: `f3536f265`

```
error: module `Rattle.early_reply.crate.needs` has no `receive-returns-then-has_end-goal` that can be named from here (names in it that begin alike: `receive-re
error: `receive` has goals that its tactic doesn't prove
goal returns-then-count-gt0, line 47 : receive-io-ensures-as-written { } io.old read.io (at_return this-call) args.buffer (option-Option-make-Some ℕ count.resul
```

## epoll_blocking_accept

source: `668408f3f65f59de`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `526336` (expected) and the other has `524288` (found)
error: `welcome` has goals that its tactic doesn't prove
goal returns-then-answer-lt0, line 165 : welcome-io-ensures-as-written { } io.old accept4_no_address-answer.io (at_return this-call) args.slot args.listener arg
```

## epoll_checks_epoll

source: `fea227512a39fab8`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types first differ where one has `known.in-Some-watch.field-0` (expected) and the other has `known.in-Some.field-0` (
error: `known.in-Some-watch.field-0` ≟ `known.in-Some.field-0`: does not hold (this comparison, made at this position, had to wait for a metavariable; it failed
```

## epoll_closes_listener

source: `e0f41b5dc356eefa`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `known.client.result` (expected) and the other has `known.args.listener` (found)
```

## epoll_closes_waiting

source: `81e97c846965f802`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `(io_after {𝓁} known.io.old known.drive.io).new` (expected), at the start, and the other has `way.cl
error: `turn` has goals that its tactic doesn't prove
goal close-else-not-drive-always, line 155 : AtEveryEvent (λ now. os-linux-close-io-always-as-written { } drive.io now this-call descriptor-else-not-drive.resul
```

## epoll_drives_empty_slot

source: `686df936631b95e5`、Rattle: `f3536f265`

```
error: expected type `known.io.old ++ [] ≡ known.drive.io`, but this has type `known.drive.io ++ [] ≡ known.drive.io`
error: as printed, the two types differ only where one has `record {is_open = known.args.slot.old.is_open; connection = known.borrow-drive.new} whole` (expected
error: expected type `known.args.slot.old.is_open ≡ true`, but this has type `Equal {𝓁} Bool known.args.slot.old.is_open false`
error: a tuple pattern takes apart a `×` type, but this binds a `Keeps listener epoll number known.args.slot.old false whole`
error: record `needs.turn-known-6` has no field `drive` (did you mean `drive-2`?)
error: record `needs.turn-known-8` has no field `drive` (did you mean `drive-2`?)
error: `turn` has goals that its tactic doesn't prove
goal drive-2-always, line 152 : AtEveryEvent (λ now. impl-Connection-drive-io-always-as-written { } io.old now this-call { old = args.slot.old.connection; new =
```

## epoll_exits_as_failure

source: `9a0de580ed9b1a84`、Rattle: `f3536f265`

```
error: expected type `◌≡◌ {A = ℕ} 1 0`, but this has type `◌≡◌ {A = ℕ} 1 1`
```

## epoll_exits_early

source: `520e50f98e4c98a2`、Rattle: `f3536f265`

```
error: `needs.main-returns-then-is_empty-goal`: module `Rattle.epoll_exits_early.crate.needs` has no `main-returns-then-is_empty-goal` that can be named from he
error: record `needs.main-known-18` has no field `not-then-stopping`
error: record `needs.main-known-31` has no field `not-then-stopping`
error: record `needs.main-known-47` has no field `after-if-stopping-2` (did you mean `after-if-stopping`?) (an operator that touches a label is read as a part o
error: record `needs.main-known-57` has no field `after-if-stopping-2` (did you mean `after-if-stopping`?) (an operator that touches a label is read as a part o
error: record `needs.main-known-65` has no field `after-if-stopping-2` (did you mean `after-if-stopping`?) (an operator that touches a label is read as a part o
error: `main` has goals that its tactic doesn't prove
goal returns-then-stopping, line 224 : main-io-ensures-as-written { } no_events loop-stopping.io (at_return this-call) 0
```

## epoll_forgets_arrivals

source: `89a5abded1159c1b`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `(known.loop-stopping.pending || known.read_news-news.result.arrived)`
```

## epoll_forgets_crowd

source: `902de399717d5612`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `known.read_news-news.result.arrived` (expected) and the other has `known.loop-stoppi
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## epoll_forgets_sigterm

source: `47ec2b820527740e`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `64` (expected) and the other has `0` (found)
```

## epoll_forgets_to_open

source: `6bbf58587378a7dc`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types are `Keeps known.args.listener known.args.epoll known.args.number record {is_open = known.args.slot.old.i…[165 
```

## epoll_gives_up_accepting

source: `4e23eb132e07f89a`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `false` (expected), right after `… known.loop-stopping.pending known.after-if-called.stopping`, and 
```

## epoll_ignores_arrival

source: `507a7db00717bf41`、Rattle: `f3536f265`

```
error: `read_news` has goals that its tactic doesn't prove
goal returns, line 138 : ⟦specs.Sorts events.now count result.ready result.arrived result.called 34⟧ where events = args.events, count = args.count, result = { 
```

## epoll_ignores_news

source: `efeacf903f40d4fd`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `known.element-news-ready.value` (expected), right after `After (Taken`, and the other has `(not kno
```

## epoll_ignores_registration

source: `c81e7bfb94acb739`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `(io_after {𝓁} known.accept4_no_address-answer.io known.epoll_ctl_add.io).new`
error: `welcome` has goals that its tactic doesn't prove
goal start-else-epoll_ctl_add-eq0-always, line 175 : AtEveryEvent (λ now. impl-Connection-start-io-always-as-written { } epoll_ctl_add.io now this-call { old = 
```

## epoll_keeps_accepting

source: `3beca96b9734263e`、Rattle: `f3536f265`

```
error: expected type `known.after-if-called.stopping ≡ true`, but this has type `Equal {𝓁} Bool known.after-if-called.stopping false`
```

## epoll_keeps_closed_slot

source: `e4ced87eaa59c87c`、Rattle: `f3536f265`

```
error: expected type `known.args.slot.new.is_open ≡ false`, but this has type `known.args.slot.new.is_open ≡ true`
```

## epoll_leaks_fd

source: `155dfc50335af828`、Rattle: `f3536f265`

```
error: `turn` has goals that its tactic doesn't prove
goal returns, line 153 : turn-io-ensures-as-written { } io.old drive.io (at_return this-call) args.slot args.ready args.crowded { }
```

## epoll_misreads_check

source: `b6e37f272256c312`、Rattle: `f3536f265`

```
error: `is_queued` has goals that its tactic doesn't prove
goal returns, line 187 : is_queued-io-ensures-as-written { } io.old poll.io (at_return this-call) args.listener (integer_eq poll.result (pos 0))
```

## epoll_misses_call

source: `e9c0dad56c1728b0`、Rattle: `f3536f265`

```
error: `read_news` has goals that its tactic doesn't prove
goal returns, line 138 : ⟦specs.Sorts events.now count result.ready result.arrived result.called 34⟧ where events = args.events, count = args.count, result = { 
```

## epoll_misses_first_slot

source: `81c9eed59568fe77`、Rattle: `f3536f265`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## epoll_misses_last_news

source: `f5a94b5e1a129f35`、Rattle: `f3536f265`

```
error: expected type `pos known.loop-index.index <ℤ known.args.count`, but this has type `pos known.loop-index.index +ℤ pos 1 <ℤ known.args.count`
```

## epoll_never_checks

source: `284f45faab37348f`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `false` (expected), right after `… known.after-if-called.stopping known.loop-number.pending`, and th
```

## epoll_never_yields

source: `bf9aee033af84345`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `false` (expected) and the other has `known.loop-stopping.pending` (found)
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## epoll_reuses_open_slot

source: `a9c6ece86001144d`、Rattle: `f3536f265`

```
error: expected type `get_elem? (set known.loop-number.slots known.loop-number.number known.borrow-turn.new) known.loop-number.number ≡ some (?3 this_target kno
error: `record {if-again-in-One : record {is : Equal {𝓁} Bool known.loop-number.again false}; element-slots-4 : record {value : Slot-Value; is : IsItem {𝓁} Slot
error: `main` has goals that its tactic doesn't prove
goal welcome-requires, line 243 : welcome-io-requires-as-written { } turn.io this-call { old = element-slots-3.value; new = borrow-welcome.new; } in-Some.field-
```

## epoll_sleeps_long

source: `8a75ad6422eded32`、Rattle: `f3536f265`

```
error: expected type `known.if-again.time ≡ 1000`, but this has type `Equal {𝓁} ℕ known.if-again.time 100000`
```

## epoll_sleeps_with_free_slot

source: `b67e54c0c8bba353`、Rattle: `f3536f265`

```
error: expected type `known.if-again.time ≡ 0`, but this has type `Equal {𝓁} ℕ known.if-again.time 1000`
```

## epoll_stops_round

source: `cbbac6cef985a86c`、Rattle: `f3536f265`

```
error: write a tuple or a record's pattern, a variable or `_` here
error: `main` has goals that its tactic doesn't prove
goal is_queued-then-trying-always, line 268 : AtEveryEvent (λ now. is_queued-io-always-as-written { } after-loop-number.io now this-call in-Some.field-0) (λ now
goal loop-stopping-preserved, line 276 : main.loop-stopping { this-call = this-call; args = args; listener = in-Some.field-0; epoll = in-Some-watch.field-0; slo
```

## epoll_stops_uncalled

source: `5de20d5448a12a3a`、Rattle: `f3536f265`

```
error: `read_news` has goals that its tactic doesn't prove
goal returns, line 138 : ⟦specs.Sorts events.now count result.ready result.arrived result.called 34⟧ where events = args.events, count = args.count, result = { 
```

## epoll_swaps_news

source: `e28552b298a5998f`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `known.loop-number.number` (expected) and the other has `(31 - known.loop-number.numb
```

## epoll_trusts_failed_check

source: `86e10a469c4bc1fa`、Rattle: `f3536f265`

```
error: `is_queued` has goals that its tactic doesn't prove
goal returns, line 187 : is_queued-io-ensures-as-written { } io.old poll.io (at_return this-call) args.listener (integer_lt (pos 0) poll.result)
```

## epoll_waits_for_idle

source: `6b4ac0fc5b66c92f`、Rattle: `f3536f265`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## epoll_wrong_event_offset

source: `1b5cd4a9c54dc68f`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `12` (expected), right after `get_elem? known.args.events.now (known.loop-index.index *`, and the ot
```

## epoll_wrong_number

source: `4338ad3e4f4289d2`、Rattle: `f3536f265`

```
error: as printed, the two types differ only where one has `known.args.number` (expected), right after `Underway known.args.listener known.args.epoll`, and the 
error: computed as far as they go, the two types differ only where one has `known.args.number` (expected) and the other has `0` (found)
```

## epoll_wrong_shutdown

source: `bc4bdff45af21b52`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `0` (expected) and the other has `1` (found)
```

## false_success

source: `03592817c0dcefcf`、Rattle: `f3536f265`

```
error: `record {in-Ok : record {field-0 : ⊤; is : Equal {𝓁} (result-Result-Value ⊤ io-error-Error-Value) known.write_all.result (result-Result-make-Ok {𝓁} ⊤ io-
```

## files_blocks

source: `dc9d3cf2e377a6d2`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `request "openat2" (4294967196 ∷ 1 ∷ 24 ∷ []) (known.split_at.result.0.now ∷ HOW-value {𝓁} ∷ [])`
error: computed as far as they go, the two types differ only where one has `9` (expected) and the other has `1` (found)
```

## files_closes_file_twice

source: `9050742e6e2b83cc`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `known.close-2.io` (expected) and the other has `known.close.io` (found)
error: `fetch` has goals that its tactic doesn't prove
goal close-2-always, line 341 : AtEveryEvent (λ now. os-linux-close-io-always-as-written { } close.io now this-call file.result) (λ now. fetch-io-always-as-writ
```

## files_drops_last_byte

source: `f372a98a594f0598`、Rattle: `f3536f265`

```
error: list a lemma about the terms that it did not look into, or the instance that you need, `grind (h a)` — `grind` found no proof.
error: `locate` has goals that its tactic doesn't prove
goal returns, line 258 : ⟦result ≡ specs.located size asked⟧ where size = args.size, asked = args.asked, result = match-asked.value
```

## files_follows_symlinks

source: `57404fe8bba2ea5b`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `request "openat2" (4294967196 ∷ 1 ∷ 24 ∷ []) (known.split_at.result.0.now ∷ HOW-value {𝓁} ∷ [])`
error: computed as far as they go, the two types differ only where one has `14` (expected) and the other has `10` (found)
```

## files_guesses_html

source: `77287463005465a6`、Rattle: `f3536f265`

```
error: `kind_of` has goals that its tactic doesn't prove
goal returns, line 81 : ⟦result.now ≡ specs.kind_of name.now⟧ where name = args.name, result = if-ends_with.value
```

## files_hidden_files

source: `421e848a4bf79eb8`、Rattle: `f3536f265`

```
error: `is_file_name` has goals that its tactic doesn't prove
goal returns-then-name-eq46, line 40 : ⟦result ≡ specs.is_file_name name.now⟧ where name = args.name, result = ltb 0 len-then-name-eq46.result
```

## files_hides_error

source: `742f75f452f3752d`、Rattle: `f3536f265`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
error: this tuple has 5 components but its type has 2 (if a component of the type is itself a product, it is written as a tuple inside the tuple: `(a , (b , c))
```

## files_keeps_without_asking

source: `7bb34a8a78a73192`、Rattle: `f3536f265`

```
error: `after_tag` has goals that its tactic doesn't prove
goal returns, line 203 : ⟦result.now ≡ specs.after_tag stays⟧ where stays = args.stays, result = if-stays.value
```

## files_leaks_on_error

source: `8109493e108490a1`、Rattle: `f3536f265`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-is_none, line 341 : fetch-io-ensures-as-written { } io.old read_all-found.io (at_return this-call) args.name args.contents (option-Option-make
```

## files_misplaces_part

source: `9ee56629a96ba884`、Rattle: `f3536f265`

```
error: as printed, the two types differ only where one has `decimal known.args.stop ≡ ?1 this_target known` (expected), right after `take known.append-count-2.r
```

## files_not_beneath

source: `0f01ee43e20de269`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `request "openat2" (4294967196 ∷ 1 ∷ 24 ∷ []) (known.split_at.result.0.now ∷ HOW-value {𝓁} ∷ [])`
error: computed as far as they go, the two types differ only where one has `14` (expected) and the other has `6` (found)
```

## files_partial_as_whole

source: `f8d1fc03103c6a4b`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `PLAIN-value {𝓁}` (expected), at the start, and the other has `before_partial_kind` (found)
```

## files_sends_from_start

source: `e04815213fe92739`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `PARTIAL-value {𝓁}` (expected), at the start, and the other has `before_partial_kind` (found)
```

## files_short_tag

source: `57c716db0af7d485`、Rattle: `f3536f265`

```
error: expected type `0 < known.loop-at.at`, but this has type `1 < known.loop-at.at`
error: `append_hex` has goals that its tactic doesn't prove
goal returns-clause-adds, line 179 : ⟦take result buffer.new ≡ take count buffer.old ++ specs.hex 16 value⟧ where buffer = args.buffer, count = args.count, valu
```

## files_slash_in_name

source: `ba0c429637cccc30`、Rattle: `f3536f265`

```
error: `is_file_byte` has goals that its tactic doesn't prove
goal returns, line 33 : ⟦result ≡ specs.is_file_byte byte⟧ where byte = args.byte, result = after-if-byte.value
```

## files_swaps_close

source: `4f9e3c595b4658e3`、Rattle: `f3536f265`

```
error: `after_size` has goals that its tactic doesn't prove
goal returns, line 121 : ⟦result.now ≡ specs.after_size stays⟧ where stays = args.stays, result = if-not-stays.value
```

## files_swaps_times

source: `4c1a8f288bdcfc02`、Rattle: `f3536f265`

```
error: `write_tag` has goals that its tactic doesn't prove
goal returns, line 191 : ⟦place.new ≡ specs.tag_of size seconds nanoseconds⟧ where place = args.place, size = args.size, seconds = args.seconds, nanoseconds = a
```

## files_trusts_short_read

source: `99a8880eebaa8832`、Rattle: `f3536f265`

```
error: `read_all` has goals that its tactic doesn't prove
goal returns-then-count-len, line 315 : read_all-io-ensures-as-written { } io.old read.io (at_return this-call) args.file args.contents (option-Option-make-Some
```

## files_unmodified_as_ok

source: `0380937ee3575c1b`、Rattle: `f3536f265`

```
error: `build_unmodified` has goals that its tactic doesn't prove
goal returns, line 237 : ⟦take result page.new ≡ specs.not_modified tag.now stays⟧ where page = args.page, tag = args.tag, stays = args.stays, result = append_t
```

## files_whole_length

source: `617ea29e51ab71c0`、Rattle: `f3536f265`

```
error: computed as far as they go, the two values differ only where one has `known.len` (found) and the other has `known.len-2` (required), in 9 places
```

## files_wrong_length

source: `9833a27afdf21517`、Rattle: `f3536f265`

```
error: `append_decimal` has goals that its tactic doesn't prove
goal returns-clause-adds, line 109 : ⟦take result buffer.new ≡ take count buffer.old ++ specs.decimal number⟧ where buffer = args.buffer, count = args.count, nu
```

## journal_no_newline

source: `02b74e75a876b58f`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `32` (expected), right after `… (known.put-end-3.result + 1) (set known.borrow-put-3.new known.put-e
```

## journal_raw_escape

source: `4ca98bd63ef3aaba`、Rattle: `f3536f265`

```
error: `shown` has goals that its tactic doesn't prove
goal returns, line 34 : ⟦result ≡ specs.shown byte⟧ where byte = args.byte, result = if-byte-le126.value
```

## journal_raw_newline

source: `40f5e905c780848b`、Rattle: `f3536f265`

```
error: `shown` has goals that its tactic doesn't prove
goal returns, line 34 : ⟦result ≡ specs.shown byte⟧ where byte = args.byte, result = after-if-byte.value
```

## journal_whole_request

source: `2f4512505e69637e`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `13` (expected) and the other has `0` (found)
```

## journal_wrong_status

source: `c80dcfc89721d776`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `9` (expected) and the other has `8` (found)
```

## leak

source: `ab6a1c32098ffdfd`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `known.borrow-receive.new` (expected), at the start, and the other has `known.respond-response.resul
```

## listener_closes_twice

source: `0380914050742293`、Rattle: `f3536f265`

```
error: `impl-Connection-close` has goals that its tactic doesn't prove
goal close-2-always, line 133 : AtEveryEvent (λ now. os-linux-close-io-always-as-written { } close.io now this-call args.self.descriptor) (λ now. impl-Connectio
goal returns, line 133 : impl-Connection-close-io-ensures-as-written { } io.old close-2.io (at_return this-call) args.self { }
```

## listener_leaks_fd

source: `86f2474e5f30273a`、Rattle: `f3536f265`

```
error: `impl-Connection-close` has goals that its tactic doesn't prove
goal returns, line 131 : impl-Connection-close-io-ensures-as-written { } io.old io.old (at_return this-call) args.self { }
```

## listener_mixes

source: `9f1f55a3553ffac1`、Rattle: `f3536f265`

```
error: record `needs.impl-Connection-talk-known-15` has no field `respond`
error: as printed, the two types first differ where one has `known.respond.result.now` (expected), right after `Sent known.args.self.now.descriptor`, and the ot
```

## listener_no_deadline

source: `a93cd9b92c9e1c70`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `5` (expected) and the other has `0` (found)
error: expected type `LimitsSending known.args.self.now.descriptor it.call`, but this has type `it.call.request ≡ request "setsockopt_sndtimeo" (known.args.self
error: expected type `LimitsSending known.args.self.now.descriptor known.setsockopt_sndtimeo-sending.ensures.io.0.call`
```

## listener_no_time_limit

source: `3871ad07b86a59b3`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.seconds-started.result`, and the o
error: as printed, the two types differ only where one has `known.seconds-now.result` (expected), right after `is_late known.seconds-started.result`, and the ot
```

## listener_reads_on

source: `b350998a52b6f6f4`、Rattle: `f3536f265`

```
error: record `needs.impl-Connection-receive-known-17` has no field `is_ready`
error: `needs.impl-Connection-receive-returns-then-is_ready-goal`: module `Rattle.listener_reads_on.crate.needs` has no `impl-Connection-receive-returns-then-is
error: `impl-Connection-receive` has goals that its tactic doesn't prove
goal returns-then-count-len, line 64 : impl-Connection-receive-io-ensures-as-written { } io.old read.io (at_return this-call) args.self args.buffer (option-Opti
```

## listener_restarts_clock

source: `eb0a24b071c5fdcf`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `known.seconds-now.result` (expected) and the other has `known.loop-started.started` 
```

## listener_send_gives_up

source: `19e8b3c975e280a3`、Rattle: `f3536f265`

```
error: `impl-Connection-send` has goals that its tactic doesn't prove
goal returns-then-count-len, line 89 : impl-Connection-send-io-ensures-as-written { } io.old write.io (at_return this-call) args.self args.response { }
```

## listener_send_no_time_limit

source: `decc13dbee8245ea`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.seconds-started.result`, and the o
error: as printed, the two types differ only where one has `known.seconds-now.result` (expected), right after `is_late known.seconds-started.result`, and the ot
```

## listener_send_restarts_clock

source: `c2bb0f791e3ee4df`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `known.seconds-started.result` (expected) and the other has `known.loop-count.started
```

## listener_send_starts_over

source: `d94d785e7d79d50a`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `(drop known.loop-count.count known.args.response.now)` (expected) and the other has 
```

## listener_silent_timeout

source: `508a959f86c89755`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types are `(x : List Exchange) × (x' : Exchange) × Path (List Exchange) (x ++ x' ∷ []) (known.loop-started.…[1399 byt
```

## listener_writes_listener

source: `a4978fcfd658812e`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `known.args.self.now.descriptor` (expected), right after `Writes`, and the other has `known.args.oth
```

## log_secretly

source: `fbbd3eacf09fbdc8`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `known.receive-count.io` (expected), right after `WritesOn 1 known.respond-response.result.now`, and
error: as printed, the two types first differ where one has `(io_after {𝓁} (no_events {𝓁}) known.receive-count.io).new` (expected), right after `WritesOn 1 know
error: `main` has goals that its tactic doesn't prove
goal write-always, line 77 : AtEveryEvent (λ now. io-write-io-always-as-written { } receive-count.io now this-call 2 { now = (&main-string-0).now; }) (λ now. ma
```

## no_bound_check

source: `0a113e919666bb5b`、Rattle: `f3536f265`

```
error: `omega`: the goal does not follow from what it read. All of that holds, and the goal fails, at `known.count.result` = 4096, `known.len.result` = 4096, `l
error: expected type `◌≡◌ {?ℓ5} {A = ?1 this_target known way} (?2 this_target known way) (?3 this_target known way)`, but this has type `known.len.result < kno
```

## no_heap_bad

source: `b21c105882c752ed`、Rattle: `f3536f265`

```
error: `has_end` has goals that its tactic doesn't prove
goal with_capacity-copy-allowed, line 20 : DoesNoMore (vec-impl-Vec-T-with_capacity-allows ℕ this-call 16) (has_end-allows this-call args.input)
goal drop-allowed, line 21 : DoesNoMore (mem-drop-allows (vec-Vec-Value ℕ alloc-Global-Value) (vec-impl-Drop-for-Vec-T-A-members ℕ alloc-Global-Value (ops-impl-
```

## read_file

source: `e84fcac956e43ac0`、Rattle: `f3536f265`

```
error: `main` has goals that proofs/ doesn't answer
goal receive-count-requires, line 74 : receive-io-requires-as-written { } no_events this-call { old = replicate 4096 0; new = borrow-receive.new; }
goal receive-count-always, line 74 : AtEveryEvent (λ now. receive-io-always-as-written { } no_events now this-call { old = replicate 4096 0; new = borrow-receiv
goal returns-else-receive, line 75 : main-io-ensures-as-written { } no_events receive-count.io (at_return this-call) 1
goal open-requires, line 77 : fs-file-impl-File-open-io-requires-as-written str-RefStr-Value fs-arguments-impl-AsPath-for-str-members (ops-impl-Drop-for-T-membe
goal open-always, line 77 : AtEveryEvent (λ now. fs-file-impl-File-open-io-always-as-written str-RefStr-Value fs-arguments-impl-AsPath-for-str-members (ops-impl
goal open-allowed, line 77 : (⟦P-AsPath.to_path-allows this-call (record { now = path }) panic ⊎ P-Drop.drop-allows this-call path panic⟧ where path = str-RefSt
goal drop-value-allowed, line 77 : (result-Result-impl-Drop-drop-panics_only_if fs-file-File-Value io-error-Error-Value (fs-file-impl-Drop-for-File-members File
goal split_at-requires, line 78 : ⟦middle ≤ length self.now⟧ where self = { now = borrow-receive.new; }, middle = in-Some.field-0
goal write_all-requires, line 79 : io-write_all-io-requires-as-written { } open.io this-call 1 respond-response.result
goal write_all-always, line 79 : AtEveryEvent (λ now. io-write_all-io-always-as-written { } open.io now this-call 1 respond-response.result) (λ now. main-io-alw
goal returns, line 82 : main-io-ensures-as-written { } no_events write_all.io (at_return this-call) match-write_all.value
```

## reflect

source: `ed2b1fe8062373ed`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `known.split_at-2.result.0.now` (expected), at the start, and the other has `known.respond-response.
```

## request_any_host_value

source: `209cc850e63659ce`、Rattle: `f3536f265`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 325 : ⟦result ≡ specs.take_header host length (header.name.now, header.value.now)⟧ where host = args.host, length = args.length, header = arg
```

## request_any_unit

source: `7a440b67f8a061e6`、Rattle: `f3536f265`

```
error: `byte_range` has goals that its tactic doesn't prove
goal returns-then-len-eq0, line 523 : ⟦result ≡ specs.byte_range value.now⟧ where value = args.value, result = match-content_length.value
goal returns-then-len-eq0-2, line 532 : ⟦result ≡ specs.byte_range value.now⟧ where value = args.value, result = option-Option-make-Some (TupleOf (cons (option-
goal returns, line 537 : ⟦result ≡ specs.byte_range value.now⟧ where value = args.value, result = match-content_length-3.value
```

## request_chunked

source: `b66a12ec377b2c24`、Rattle: `f3536f265`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 322 : ⟦result ≡ specs.take_header host length (header.name.now, header.value.now)⟧ where host = args.host, length = args.length, header = arg
```

## request_control_bytes

source: `cf013b5e62f440b9`、Rattle: `f3536f265`

```
error: `is_target` has goals that its tactic doesn't prove
goal loop-byte-preserved, line 89 : is_target.loop-byte { this-call = this-call; args = args; bytes = args.bytes; byte-iterator = borrow-next.new; byte-iterator
```

## request_empty_method

source: `eb0e585aa533a813`、Rattle: `f3536f265`

```
error: `is_method` has goals that its tactic doesn't prove
goal returns, line 82 : ⟦result ≡ specs.is_method bytes.now⟧ where bytes = args.bytes, result = true
```

## request_exact_case

source: `332ab3170a472655`、Rattle: `f3536f265`

```
error: `needs.same_name-returns-then-lower-lower-goal`: module `Rattle.request_exact_case.crate.needs` has no `same_name-returns-then-lower-lower-goal` that can
error: record `needs.same_name-known-10` has no field `lower`
error: `same_name` has goals that its tactic doesn't prove
goal returns-then-one-other, line 193 : ⟦result ≡ specs.same_name one.now other.now⟧ where one = args.one, other = args.other, result = false
```

## request_first_of_two

source: `07053c13c4146c7d`、Rattle: `f3536f265`

```
error: `lone` has goals that its tactic doesn't prove
goal rows-preserved, line 564 : lone.rows { this-call = this-call; args = args; headers = args.headers; name = args.name; rest = in-Some-next_header.field-0.1; 
```

## request_first_row_only

source: `024de8ea646ebb41`、Rattle: `f3536f265`

```
error: `stays_open` has goals that its tactic doesn't prove
goal returns-then-len-len, line 452 : ⟦result ≡ specs.stays_open input.now⟧ where input = args.input, result = true
```

## request_first_tag_only

source: `1e5d41b489f27910`、Rattle: `f3536f265`

```
error: expected type `◌≡◌ {?ℓ9} {A = ?5 this_target known} (?6 this_target known) (?7 this_target known)`, but this has type `known.len.result ≤ known.len-2.res
error: expected type `known.len.result ≢ known.len-2.result`, but this has type `known.len-2.result < known.len.result`
```

## request_forgets_body

source: `5115ef223b295522`、Rattle: `f3536f265`

```
error: `finish` has goals that its tactic doesn't prove
goal returns, line 339 : ⟦result ≡ specs.add_to used (specs.conclude host length)⟧ where host = args.host, length = args.length, used = args.used, result = opti
```

## request_ignores_close

source: `46061f0fa34d8244`、Rattle: `f3536f265`

```
error: `allows_next` has goals that its tactic doesn't prove
goal returns, line 432 : ⟦result ≡ specs.allows_next (header.name.now, header.value.now)⟧ where header = args.header, result = true
```

## request_ignores_if_range

source: `b3b07c259ae85bd4`、Rattle: `f3536f265`

```
error: `asks_range` has goals that its tactic doesn't prove
goal returns-then-not-is_same_file, line 581 : ⟦result ≡ specs.asks_range input.now tag.now⟧ where input = args.input, tag = args.tag, result = option-Option-ma
goal returns, line 586 : ⟦result ≡ specs.asks_range input.now tag.now⟧ where input = args.input, tag = args.tag, result = after-match-lone.value
```

## request_last_row_only

source: `37c568c265ab6fba`、Rattle: `f3536f265`

```
error: `names_tag` has goals that its tactic doesn't prove
goal rows-preserved, line 506 : names_tag.rows { this-call = this-call; args = args; input = args.input; tag = args.tag; line = in-Some.field-0; rest = in-Some-
```

## request_line_feed_only

source: `458bf0cb2c4ef82c`、Rattle: `f3536f265`

```
error: `parse_header` has goals that its tactic doesn't prove
goal returns, line 174 : ⟦elim result [ Some it ↦ specs.parse_header row.now ≡ Some (it.name.now, it.value.now) | None ↦ specs.parse_header row.now ≡ None ]⟧ wh
```

## request_no_host

source: `3fd51280d2dc547e`、Rattle: `f3536f265`

```
error: `finish` has goals that its tactic doesn't prove
goal returns, line 336 : ⟦result ≡ specs.add_to used (specs.conclude host length)⟧ where host = args.host, length = args.length, used = args.used, result = matc
```

## request_no_version

source: `4f0f1441ac6a76aa`、Rattle: `f3536f265`

```
error: `parse_line` has goals that its tactic doesn't prove
goal returns, line 114 : ⟦elim result [ Some it ↦ specs.parse_line input.now ≡ Some (it.method.now, it.target.now, it.rest.now) | None ↦ specs.parse_line input.
```

## request_out_of_bounds

source: `14391b9ea9b037b6`、Rattle: `f3536f265`

```
error: `is_target` has goals that its tactic doesn't prove
goal in_bounds-bytes, line 94 : 0 < (length args.bytes.now)
```

## request_overflow

source: `10a111b584dc903b`、Rattle: `f3536f265`

```
error: `needs.content_length-returns-then-number-gt1000000000000000-goal`: module `Rattle.request_overflow.crate.needs` has no `content_length-returns-then-numb
error: `content_length` has goals that its tactic doesn't prove
goal loop-digit-preserved, line 291 : content_length.loop-digit { this-call = this-call; args = args; value = args.value; digits = word-digits.result; number = 
```

## request_query_space

source: `0aa6b6edbdd1c30f`、Rattle: `f3536f265`

```
error: `is_target` has goals that its tactic doesn't prove
goal loop-byte-preserved, line 89 : is_target.loop-byte { this-call = this-call; args = args; bytes = args.bytes; byte-iterator = borrow-next.new; byte-iterator
```

## request_refuses_dash

source: `7e9d446890ca21ab`、Rattle: `f3536f265`

```
error: `is_method` has goals that its tactic doesn't prove
goal returns-else-byte, line 79 : ⟦result ≡ specs.is_method bytes.now⟧ where bytes = args.bytes, result = false
```

## request_refuses_weak

source: `10d8bda0e3bfd1f0`、Rattle: `f3536f265`

```
error: `is_this` has goals that its tactic doesn't prove
goal returns, line 463 : ⟦result ≡ specs.is_this tag.now item.now⟧ where tag = args.tag, item = args.item, result = eq.result
```

## request_reversed_range

source: `f871fb230cb7f912`、Rattle: `f3536f265`

```
error: `byte_range` has goals that its tactic doesn't prove
goal returns, line 537 : ⟦result ≡ specs.byte_range value.now⟧ where value = args.value, result = match-content_length-3.value
```

## request_skips_bad_row

source: `6aa3bcd511ec5cc7`、Rattle: `f3536f265`

```
error: record `needs.read_headers-known-15` has no field `in-Some` (did you mean `in-None`?)
error: `read_headers` has goals that its tactic doesn't prove
goal rows-preserved-2, line 370 : read_headers.rows { this-call = this-call; args = args; input = args.input; start = args.start; rest = after-rest-2.result; us
goal rows-smaller-2, line 370 : (read_headers.rows-measure { args = { input = args.input.now; start = args.start; }; input = args.input.now; rest = after-rest-2
```

## request_space_in_name

source: `2029ad2f8394f3b0`、Rattle: `f3536f265`

```
error: `is_name_byte` has goals that its tactic doesn't prove
goal returns, line 133 : ⟦result ≡ specs.is_name_byte byte⟧ where byte = args.byte, result = after-if-byte.value
```

## request_star_among_tags

source: `10be922812d8752d`、Rattle: `f3536f265`

```
error: `is_this` has goals that its tactic doesn't prove
goal returns, line 463 : ⟦result ≡ specs.is_this tag.now item.now⟧ where tag = args.tag, item = args.item, result = after-if-eq.value
```

## request_swapped

source: `1696f8a8e14fec04`、Rattle: `f3536f265`

```
error: list a lemma about the terms that it did not look into, or the instance that you need, `grind (h a)` — `grind` found no proof.
error: `parse` has goals that its tactic doesn't prove
goal returns-clause-computed, line 398 : ⟦elim result [ Some it ↦ specs.parse input.now ≡ Some (it.method.now, it.target.now, it.size) | None ↦ specs.parse inpu
```

## request_tag_by_prefix

source: `b88c4303226f22b3`、Rattle: `f3536f265`

```
error: `is_this` has goals that its tactic doesn't prove
goal returns, line 463 : ⟦result ≡ specs.is_this tag.now item.now⟧ where tag = args.tag, item = args.item, result = starts_with-2.result
```

## request_two_hosts

source: `d5150ec1c1044aa5`、Rattle: `f3536f265`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 325 : ⟦result ≡ specs.take_header host length (header.name.now, header.value.now)⟧ where host = args.host, length = args.length, header = arg
```

## request_two_lengths

source: `92578f4c2de706a2`、Rattle: `f3536f265`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 325 : ⟦result ≡ specs.take_header host length (header.name.now, header.value.now)⟧ where host = args.host, length = args.length, header = arg
```

## request_unfinished

source: `ae49893951a27c73`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `known.finish.result` (expected) and the other has `none` (found)
error: record `needs.read_headers-known-10` has no field `finish`
```

## request_zero_in_value

source: `8e87aa91587a966a`、Rattle: `f3536f265`

```
error: `is_value` has goals that its tactic doesn't prove
goal loop-byte-preserved, line 150 : is_value.loop-byte { this-call = this-call; args = args; bytes = args.bytes; byte-iterator = borrow-next.new; byte-iterator
```

## web_file_accepts_blocking

source: `ae1df5760bf323ae`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `(main {𝓁}).File-ghosts.allows` (expected), right after `MayDo`, and the other has `(ghost_for {𝓁} S
error: as printed, the two types differ only where one has `accept_flags` (expected), right after `IsAccept known.in-Some.field-0.0`, and the other has `524288`
```

## web_file_always_unmodified

source: `b475745ada02de0b`、Rattle: `f3536f265`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-names_tag-clause-right, line 231 : ⟦specs.IsRight request.now (specs.found_as result tag.new)⟧ where request = args.request, tag = args.tag, r
```

## web_file_answers_early

source: `7edf206a50eb40b8`、Rattle: `f3536f265`

```
error: `receive` has goals that its tactic doesn't prove
goal returns-then-count-eq0, line 187 : (receive-clauses generics.File-ghosts args.connection args.place args.yields args.crowded).ensures (option-Option-make-S
```

## web_file_answers_silence

source: `9ace749a2ca09a2c`、Rattle: `f3536f265`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## web_file_any_address

source: `6a8c2a931d10d8d8`、Rattle: `f3536f265`

```
error: expected type `AtEveryEvent {𝓁, 0, 0} (λ now. os-linux-bind-io-always-as-written {𝓁} record {} before.before.setsockopt_reuseaddr.io now (before.before.a
```

## web_file_claims_keep_alive

source: `81394267a14f5415`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `persists known.split_at-request.result.0.now` (expected), at the start, and the other has `true` (f
```

## web_file_cuts_large_file

source: `71767dc2651584b6`、Rattle: `f3536f265`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## web_file_drains_without_end

source: `909a43b67dcdd2e2`、Rattle: `f3536f265`

```
error: expected type `known.loop-total.total < leftover`, but this has type `known.loop-total.total < 9437184`
```

## web_file_follows_symlinks

source: `007d91db2dff0eed`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `526592` (expected) and the other has `657664` (found)
error: as printed, the two types differ only where one has `657664` (expected), right after `IsOpenWith`, and the other has `526592` (found)
error: as printed, the two types first differ where one has `657664` (expected), right after `IsOpenWith`, and the other has `526592` (found)
```

## web_file_forgets_late

source: `79340916b836dd9c`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `false` (expected) and the other has `true` (found)
```

## web_file_forgets_listener

source: `69c2cd2023e74a00`、Rattle: `f3536f265`

```
error: `needs.main-epoll_ctl_mod-requires-goal`: module `Rattle.web_file_forgets_listener.crate.needs` has no `main-epoll_ctl_mod-requires-goal` that can be nam
error: `needs.main-epoll_ctl_mod-always-goal`: module `Rattle.web_file_forgets_listener.crate.needs` has no `main-epoll_ctl_mod-always-goal` that can be named f
error: `main` has goals that its tactic doesn't prove
goal epoll_ctl_del-always, line 482 : AtEveryEvent (λ now. os-linux-epoll_ctl_del-io-always-as-written { } loop-number.io now this-call in-Some.field-0.1 2 in-S
```

## web_file_forgets_other_tag

source: `f0817ace902ccb94`、Rattle: `f3536f265`

```
error: `answer_file` has goals that its tactic doesn't prove
goal returns, line 283 : ⟦result.now ≡ specs.file_answer stays request.now name.now with_body (specs.found_as found tag.now)⟧ where stays = args.stays, request 
```

## web_file_forgets_size

source: `f6e42a3377fdb59f`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `known.size-bytes.result` (expected) and the other has `known.size-bytes.result * 0` 
```

## web_file_head_with_body

source: `5c3b768908af7e5d`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `true` (expected), right after `… known.split_at-request.result.0.now way.in-Some-wanted.field-0.0.n
```

## web_file_ignores_clock

source: `cf715ea4f83af2c9`、Rattle: `f3536f265`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 144 : ⟦specs.Checks limit (specs.instant started) connection.old.file connection.new.file result⟧ where connection = args.connection, started
```

## web_file_ignores_tag

source: `1284430eba65a459`、Rattle: `f3536f265`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-clause-right, line 247 : ⟦specs.IsRight request.now (specs.found_as result tag.new)⟧ where request = args.request, tag = args.tag, result = Found-m
```

## web_file_late_as_bad

source: `c19c7bb458419987`、Rattle: `f3536f265`

```
error: computed as far as they go, the two indices differ only where one has `56 ∷ 32 ∷ 82 ∷ 101 ∷ 113 ∷ 117 ∷ 101 ∷ 115 ∷ 116 ∷ 32 ∷ 84 ∷ 105 ∷ 109 ∷ 1…[1523 b
```

## web_file_lingers_long

source: `cf9ab60764a0b09f`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `linger_limit` (expected), right after `Checks`, and the other has `200000000000` (found)
```

## web_file_long_time_limit

source: `f65357a59b742c4d`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `time_limit` (expected), right after `Checks`, and the other has `100000000000` (found)
```

## web_file_opens_unasked

source: `460fc14d90e4118b`、Rattle: `f3536f265`

```
error: as printed, the two types differ only where one has `104 ∷ 101 ∷ 108 ∷ 108 ∷ 111 ∷ 46 ∷ 104 ∷ 116 ∷ 109 ∷ 108 ∷ [], known.in-Some-wanted.field-0.1`
error: as printed, the two types first differ where one has `way.in-Some-wanted.field-0.0.now` (expected), right after `… ) known.in-Some.is known.next.ensures.
```

## web_file_outside_as_whole

source: `7f01461c0d3df02e`、Rattle: `f3536f265`

```
error: `answer_file` has goals that its tactic doesn't prove
goal returns, line 283 : ⟦result.now ≡ specs.file_answer stays request.now name.now with_body (specs.found_as found tag.now)⟧ where stays = args.stays, request 
```

## web_file_range_on_head

source: `8b37d463e862ea3b`、Rattle: `f3536f265`

```
error: `answer_file` has goals that its tactic doesn't prove
goal returns, line 283 : ⟦result.now ≡ specs.file_answer stays request.now name.now with_body (specs.found_as found tag.now)⟧ where stays = args.stays, request 
```

## web_file_reads_after_ready

source: `f2e8a7caf8b842d5`、Rattle: `f3536f265`

```
error: expected type `is_ready (take known.loop-size.size known.loop-size.place) ≡ false`, but this has type `is_ready (take 0 known.loop-size.place) ≡ false`
error: expected type `is_ready (take known.loop-size.size known.loop-size.place) ≡ true`, but this has type `is_ready (take 0 known.loop-size.place) ≡ true`
```

## web_file_reads_before_tag

source: `190714ef260eea55`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `known.borrow-read-2.new` (expected) and the other has `known.in-Ok.field-0` (found),
error: as printed, the two types first differ where one has `known.in-Ok.field-0` (expected), right after `Made`, and the other has `known.borrow-read-2.new` (f
error: record `needs.fetch-known-11` has no field `loop-count`
error: as printed, the two types first differ where one has `known.read.result` (expected), at the start, and the other has `known.read-2.result` (found)
error: `record {loop-count-test : record {is : known.loop-count.count < 65536}; borrow-deref_mut : record {new : boxed-Box-Value (ListOf ℕ) alloc-Global-Value};
error: `fetch` has goals that its tactic doesn't prove
goal read-2-requires, line 238 : ⟦not_empty : 0 < length buffer.old; allowed : specs.fs.MayDo allows (file self.old).session (specs.fs.IsRead (file self.old).de
```

## web_file_reads_when_late

source: `4eec656892e646db`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `false` (expected) and the other has `true` (found)
error: computed as far as they go, the two types differ only where one has `true` (expected) and the other has `false` (found)
```

## web_file_restarts_clock

source: `818e97fb769c2dd5`、Rattle: `f3536f265`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 144 : ⟦specs.Checks limit (specs.instant started) connection.old.file connection.new.file result⟧ where connection = args.connection, started
```

## web_file_retries_failed_read

source: `7240780c6b3c63ea`、Rattle: `f3536f265`

```
error: `is_nothing_yet` has goals that its tactic doesn't prove
goal returns, line 133 : ⟦result ≡ true → error.now ≡ 11⟧ where error = args.error, result = after-if-eq.value
```

## web_file_rounds_time

source: `4a8ace453ac4071c`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `known.cast_unsigned-2.result` (expected) and the other has `known.cast_unsigned-2.re
```

## web_file_says_close_then_stays

source: `25af2a7046f5f223`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `false` (expected), right after `respond`, and the other has `known.after-if-not-late.stays` (found)
```

## web_file_sends_from_start

source: `1a5c4aa589bca579`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `0` (expected), right after `length (drop`, and the other has `known.loop-start.start` (found)
error: as printed, the two types differ only where one has `drop 0 known.args.response.now ≡ ?2 this_target generics known` (expected), right after `take known.
error: computed as far as they go, the two values differ only where one has `known.args.response.now` (found) and the other has `(drop known.loop-start.start kn
```

## web_file_sends_when_late

source: `e2c44dfb848a127c`、Rattle: `f3536f265`

```
error: expected type `beq known.in-Some.field-0 false ≡ true`, but this has type `Equal {𝓁} Bool (beq known.in-Some.field-0 true) true`
error: record `needs.linger-known-17` has no field `if-is_late-eq` (did you mean `if-is_late-eq0`?)
```

## web_file_shuts_after_cut

source: `36c2f2b5e1162d5c`、Rattle: `f3536f265`

```
error: `converse` has goals that its tactic doesn't prove
goal linger-requires-clause-made, line 382 : ⟦specs.HasMade connection.old.file.session⟧ where connection = { old = borrow-send.new; new = borrow-linger.new; }
goal linger-requires-clause-said, line 382 : ⟦specs.HasSaid false connection.old.file⟧ where connection = { old = borrow-send.new; new = borrow-linger.new; }
```

## web_file_shuts_both

source: `37c9f5d2aa86022e`、Rattle: `f3536f265`

```
error: expected type `net-logged-impl-Connection-shutdown-requires-as-written generics.File-ghosts record {} known.this-call record {old = known.args.connection
error: computed as far as they go, the two types differ only where one has `1` (expected) and the other has `2` (found)
```

## web_file_stays_after_304

source: `4db9deabe14aea7f`、Rattle: `f3536f265`

```
error: `answer_file` has goals that its tactic doesn't prove
goal returns, line 283 : ⟦result.now ≡ specs.file_answer stays request.now name.now with_body (specs.found_as found tag.now)⟧ where stays = args.stays, request 
```

## web_file_stays_after_close

source: `7343525b6879728d`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `true` (expected), right after `Saying`, and the other has `false` (found)
```

## web_file_stays_after_cut

source: `d5a2eb43e3610896`、Rattle: `f3536f265`

```
error: `send` has goals that its tactic doesn't prove
goal returns-else-is_late, line 300 : (send-clauses generics.File-ghosts args.connection args.response args.stays).ensures true
```

## web_file_tags_directory

source: `3afd7ad42c92a773`、Rattle: `f3536f265`

```
error: as printed, the two types differ only where one has `false` (expected), right after `is_file (status_in known.metadata-status.ensures.value.0) ≡`, and th
error: expected type `is_file known.in-Ok-metadata.field-0 ≡ true`, but this has type `is_file known.in-Ok-metadata.field-0 ≡ false`
```

## web_file_tags_too_large

source: `1082d2d2d41da2f6`、Rattle: `f3536f265`

```
error: expected type `?1 this_target generics known < largest`, but this has type `known.size-bytes.result ≤ 65536` — here `?1` is the implicit argument {size} 
```

## web_file_trusts_broken_clock

source: `b6e56c4966d1e7f8`、Rattle: `f3536f265`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 144 : ⟦specs.Checks limit (specs.instant started) connection.old.file connection.new.file result⟧ where connection = args.connection, started
```

## web_file_trusts_failed_read

source: `9692b902904394b5`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `(read known.args.tag.new (take known.loop-count.count known.borrow-deref_mut.new))` 
```

## web_file_unread_as_read

source: `e19bffd2c2aabd69`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `read known.args.tag.new []` (expected) and the other has `unread known.args.tag.new`
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-names_tag-clause-right, line 231 : ⟦specs.IsRight request.now (specs.found_as result tag.new)⟧ where request = args.request, tag = args.tag, r
```

## web_file_writable

source: `442afa5a099f9397`、Rattle: `f3536f265`

```
error: computed as far as they go, the two types differ only where one has `657666` (expected) and the other has `657664` (found)
error: as printed, the two types differ only where one has `657664` (expected), right after `IsOpenWith`, and the other has `657666` (found)
error: as printed, the two types first differ where one has `657664` (expected), right after `IsOpenWith`, and the other has `657666` (found)
```

## wrong_length

source: `19c0dc8ed254c3cc`、Rattle: `f3536f265`

```
error: as printed, the two types first differ where one has `pages-HOME-value {𝓁}` (expected), at the start, and the other has `home` (found)
```
