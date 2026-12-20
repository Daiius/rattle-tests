# 壊した版の検査結果

check.sh が書き出す（手で直さない）。Rattle の commit は `3237c1496bb7566637d2bacf51c67d8c984d4e56`。

## answers_any_method

source: `538f7dae86fadcb8`

```
error: `for_get` has goals that its tactic doesn't prove
goal returns, line 63 : ⟦result.now ≡ specs.for_get stays method.now page.now⟧ where stays = args.stays, method = args.method, page = args.page, result = if-len
```

## answers_any_name

source: `8da5f0727eb31236`

```
error: `named` has goals that its tactic doesn't prove
goal returns, line 177 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.named path.now with_body⟧ where path = args.path, with_body = ar
```

## answers_cuts_at_percent

source: `b0ddfeeff3bc6bd8`

```
error: record `needs.decoded-known-20` has no field `split_at` (did you mean `split_at-2`?)
error: `decoded` has goals that its tactic doesn't prove
goal returns-else-unescape, line 139 : ⟦result.now ≡ specs.decoded path.now⟧ where path = args.path, result = split_at.result.0
```

## answers_cuts_large_file

source: `c3d29c0dc4070cb8`

```
error: `file_response` has goals that its tactic doesn't prove
goal returns, line 233 : ⟦result.now ≡ specs.file_response stays input.now name.now with_body (specs.found_in found contents.now)⟧ where stays = args.stays, inp
```

## answers_early

source: `49b5abbc42e2fdb8`

```
error: `has_end` has goals that its tactic doesn't prove
goal returns-then-starts_with, line 25 : ⟦result ≡ specs.has_end input.now⟧ where input = args.input, result = true
```

## answers_eats_two

source: `37a9e90499a0841e`

```
error: as printed, the two types differ only where one has `2` (expected), right after `decode known.loop-rest.rest.now ≡ put way.in-Some.field-0 (decode (drop`
```

## answers_file_for_post

source: `b6957516b20219d8`

```
error: `wanted` has goals that its tactic doesn't prove
goal returns, line 200 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.wanted input.now⟧ where input = args.input, result = after-if-si
```

## answers_file_head_body

source: `59a9a61477b63c9b`

```
error: `wanted` has goals that its tactic doesn't prove
goal returns, line 200 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.wanted input.now⟧ where input = args.input, result = after-if-si
```

## answers_forgets_high

source: `ff70a86cdb3295e1`

```
error: `unescape` has goals that its tactic doesn't prove
goal returns, line 124 : ⟦specs.Unescapes rest.now result⟧ where rest = args.rest, result = option-Option-make-Some ℕ (in-Some.field-0 + in-Some-digit.field-0)
```

## answers_forgets_to_say

source: `b253295fd8b744b5`

```
error: `route` has goals that its tactic doesn't prove
goal returns, line 78 : ⟦result.now ≡ specs.route stays method.now path.now⟧ where stays = args.stays, method = args.method, path = args.path, result = if-same.
```

## answers_head_cut_short

source: `206ab145b3c02491`

```
error: as printed, the two types differ only where one has `2` (expected), right after `take (known.loop-count.count +`, and the other has `4` (found)
```

## answers_head_with_body

source: `ce8051fefc51476d`

```
error: `reply` has goals that its tactic doesn't prove
goal returns, line 92 : ⟦result.now ≡ specs.reply stays size method.now path.now⟧ where stays = args.stays, size = args.size, method = args.method, path = args.
```

## answers_hides_health

source: `fc14ac37fa28f970`

```
error: `wanted` has goals that its tactic doesn't prove
goal returns, line 200 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.wanted input.now⟧ where input = args.input, result = if-size-gt4
```

## answers_ignores_body

source: `686466fe4bc42bc9`

```
error: `is_ready` has goals that its tactic doesn't prove
goal returns, line 246 : ⟦result ≡ specs.is_ready input.now⟧ where input = args.input, result = true
```

## answers_keeps_query

source: `9d843574bb553d50`

```
error: `respond` has goals that its tactic doesn't prove
goal returns, line 166 : ⟦result.now ≡ specs.respond stays input.now⟧ where stays = args.stays, input = args.input, result = match-parse.value-2
```

## answers_no_limit

source: `27003e587843d410`

```
error: `full_reply` has goals that its tactic doesn't prove
goal returns, line 85 : ⟦result.now ≡ specs.full_reply stays size method.now path.now⟧ where stays = args.stays, size = args.size, method = args.method, path = 
```

## answers_raw_path

source: `feaea3c953d8f3ac`

```
error: `respond` has goals that its tactic doesn't prove
goal returns, line 166 : ⟦result.now ≡ specs.respond stays input.now⟧ where stays = args.stays, input = args.input, result = match-parse.value-2
```

## answers_stays_anyway

source: `ac87287a8505d0d2`

```
error: `persists` has goals that its tactic doesn't prove
goal returns, line 259 : ⟦result ≡ specs.persists input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_stays_with_rest

source: `d5e3acf5a241fd2f`

```
error: `persists` has goals that its tactic doesn't prove
goal returns, line 259 : ⟦result ≡ specs.persists input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_waits_for_large

source: `4eb57c32a526ec51`

```
error: `is_ready` has goals that its tactic doesn't prove
goal returns, line 246 : ⟦result ≡ specs.is_ready input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_whole_buffer

source: `942bd69d438fcc71`

```
error: `file_response` has goals that its tactic doesn't prove
goal returns, line 233 : ⟦result.now ≡ specs.file_response stays input.now name.now with_body (specs.found_in found contents.now)⟧ where stays = args.stays, inp
```

## answers_wrong_hex

source: `c1ed916035fd4483`

```
error: `digit` has goals that its tactic doesn't prove
goal returns, line 108 : ⟦result ≡ specs.digit byte⟧ where byte = args.byte, result = after-if-byte.value
goal returns-clause-small, line 108 : ⟦(it : ℕ) → result ≡ Some it → it < 16⟧ where result = after-if-byte.value
```

## clock_long_time_limit

source: `995fc6bf1f90f11d`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 36 : ⟦result ≡ specs.is_late started now⟧ where started = args.started, now = args.now, result = after-if-now-started.value
```

## clock_trusts_broken_clock

source: `56dab6f344d07ccd`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns-else-now, line 34 : ⟦result ≡ specs.is_late started now⟧ where started = args.started, now = args.now, result = false
```

## clock_wall_clock

source: `fd62e0d5838f8727`

```
error: `seconds` has goals that its tactic doesn't prove
goal clock_gettime-answer-always, line 18 : AtEveryEvent (λ now. os-linux-clock_gettime-io-always-as-written { } io.old now this-call 0 { old = replicate 16 0; 
goal returns-then-answer-ne0, line 20 : seconds-io-ensures-as-written { } io.old clock_gettime-answer.io (at_return this-call) (option-Option-make-None ℕ)
goal returns, line 23 : seconds-io-ensures-as-written { } io.old clock_gettime-answer.io (at_return this-call) (option-Option-make-Some ℕ from_le_bytes.result)
```

## connection_answers_unasked

source: `c485730e9f60dfff`

```
error: expected type `known.args.self.old.served ≤ 0`, but this has type `known.args.self.old.count ≤ 0` — `omega` may prove what is wanted; `omega h` also read
error: expected type `0 < known.args.self.old.served`, but this has type `0 < known.args.self.old.count` — `omega` may prove what is wanted; `omega h` also read
```

## connection_closes_when_blocked

source: `612e37fa8657672b`

```
error: computed as far as they go, the two types differ, and at least one is too long to quote (over 4096 bytes)
error: this λ is checked against `Unit {0}`, which is not a function or extension (path) type
```

## connection_endless_requests

source: `a457256f19dafac9`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## connection_forgets_served

source: `6461a528f7d49f67`

```
error: `needs.impl-Connection-drive-overflow_add-served-goal`: module `Rattle.connection_forgets_served.crate.needs` has no `impl-Connection-drive-overflow_add-
error: as printed, the two types first differ where one has `(known.if-sending.self.served + 1)` (expected), right after `Round`, and the other has `known.if-se
error: as printed, the two types agree until one ends (found), and the other goes on with `+ 1` (expected)
```

## connection_keeps_not_trying

source: `d595e30f1d95022b`

```
error: computed as far as they go, the two types differ only where one has `known.args.ready` (expected) and the other has `true` (found), in 2 places
```

## connection_keeps_old_clock

source: `3dddbc98a5bc8d6f`

```
error: `impl-Connection-reply` has goals that its tactic doesn't prove
goal returns, line 129 : impl-Connection-reply-io-ensures-as-written { } io.old io.old (at_return this-call) args.self args.size args.stays { }
```

## connection_keeps_old_count

source: `87733adb89710529`

```
error: `omega`: the goal does not follow from what it read. All of that holds, and the goal fails, at `known.args.self.old.count` = 4096. It read 8 hypotheses a
error: as printed, the two types differ only where one has `(take known.args.self.old.count known.args.self.old.input)` (expected), right after `Transfers known
error: as printed, the two types differ only where one has `false` (expected), right after `is_ready (take known.args.self.old.count known.args.self.old.input) 
```

## connection_logs_error_as_whole

source: `465ef936fe5b89fe`

```
error: as printed, the two types differ only where one has `known.note-then-is_late.io` (expected), right after `known.io.old ++ known.seconds-now.ensures.io.0 
error: `impl-Connection-send` has goals that its tactic doesn't prove
goal note-then-is_late-always, line 194 : AtEveryEvent (λ now. impl-Connection-note-io-always-as-written { } seconds-now.io now this-call { now = args.self.old;
```

## connection_logs_nothing_asked

source: `3a85c6bf7c14f6c9`

```
error: `impl-Connection-reply` has goals that its tactic doesn't prove
goal returns, line 130 : impl-Connection-reply-io-ensures-as-written { } io.old seconds-started.io (at_return this-call) args.self args.size args.stays { }
```

## connection_logs_to_client

source: `45cfd31159344d47`

```
error: `impl-Connection-note` has goals that its tactic doesn't prove
goal write-always, line 177 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call args.self.now.descriptor split_at.result.0) (λ now. im
goal returns, line 177 : impl-Connection-note-io-ensures-as-written { } io.old write.io (at_return this-call) args.self { }
```

## connection_logs_too_little

source: `df35af19225cc077`

```
error: `impl-Connection-note` has goals that its tactic doesn't prove
goal write-always, line 177 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call 1 split_at.result.0) (λ now. impl-Connection-note-io-a
goal returns, line 177 : impl-Connection-note-io-ensures-as-written { } io.old write.io (at_return this-call) args.self { }
```

## connection_logs_twice

source: `893298ccc1925a9d`

```
error: as printed, the two types differ only where one has `known.note-then-count-size.io` (expected), right after `known.io.old ++ known.note.ensures.io.0 ∷ []
error: `impl-Connection-send` has goals that its tactic doesn't prove
goal note-then-count-size-always, line 190 : AtEveryEvent (λ now. impl-Connection-note-io-always-as-written { } note.io now this-call { now = args.self.old; }) 
```

## connection_never_yields

source: `fdb61b677bbaf7ef`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## connection_no_time_limit

source: `8b3776f800b87ea4`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.args.self.old.started`, and the ot
```

## connection_reports_wait_as_over

source: `e10cfa463eb1e593`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
error: expected type `Driven known.args.ready known.args.self.old known.args.self.new known.after-if-crowded.value (transport {A = After (Moves known.args.ready
```

## connection_send_gives_up

source: `4950d71531453c22`

```
error: computed as far as they go, the two types differ, and at least one is too long to quote (over 4096 bytes)
```

## connection_send_no_time_limit

source: `d2177b94f85049a4`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.args.self.old.started`, and the ot
```

## connection_sends_from_start

source: `7d750875769fc7c9`

```
error: as printed, the two types first differ where one has `0` (expected), right after `drop`, and the other has `known.args.self.old.count` (found)
```

## connection_sends_whole_page

source: `e13d27336c6440be`

```
error: `impl-Connection-reply` has goals that its tactic doesn't prove
goal returns, line 130 : impl-Connection-reply-io-ensures-as-written { } io.old seconds-started.io (at_return this-call) args.self args.size args.stays { }
```

## connection_stays_anyway

source: `314339a8bb87bedc`

```
error: expected type `persists known.split_at-input.result.0.now ≡ ?1 this_target known way`, but this has type `true ≡ true`
error: expected type `persists known.split_at-input.result.0.now ≡ ?1 this_target known arm way`, but this has type `true ≡ true`
```

## connection_swaps_done

source: `858f72bf4ac1255c`

```
error: this tuple has 3 components but its type has 2 (if a component of the type is itself a product, it is written as a tuple inside the tuple: `(a , (b , c))
error: expected type `Unit {0}`, but this has type `known.args.self.old.served < 99` — one side (expected) is shown computed, as a hole's goal is
```

## connection_waits_after_end

source: `480165d5159fefa3`

```
error: a tuple is checked against `Pausing known.args.self.new (calls ++ known.seconds-now.ensures.io.0 ∷ known.read.ensures.io.0.call ∷ [])`, which is not a `×
error: expected type `Tried known.args.ready known.args.self.old.served known.args.self.old.descriptor (Step-make-Wait {𝓁}) (known.seconds-now.ensures.io.0 ∷ kn
```

## connection_waits_after_error

source: `51d4c5adfc78905c`

```
error: computed as far as they go, the two types differ, and at least one is too long to quote (over 4096 bytes)
error: this λ is checked against `Unit {0}`, which is not a function or extension (path) type
```

## connection_waits_before_writing

source: `58c3aca2ffeb4ffe`

```
error: as printed, the two types first differ where one has `Pausing` (expected), at the start, and the other has `Holds` (found)
error: expected type `Tried known.args.ready known.args.self.old.served known.args.self.old.descriptor (Step-make-Wait {𝓁}) (known.seconds-now.ensures.io.0 ∷ kn
```

## connection_yields_busy

source: `a9b23f9ea0e2f47e`

```
error: `impl-Connection-is_idle` has goals that its tactic doesn't prove
goal returns, line 213 : ⟦result ≡ specs.is_idle self.now⟧ where self = args.self, result = after-if-count-eq0.value
```

## early_reply

source: `2605e4b0e5927325`

```
error: module `Rattle.early_reply.crate.needs` has no `receive-returns-then-has_end-goal` that can be named from here (names in it that begin alike: `receive-re
error: `receive` has goals that its tactic doesn't prove
goal returns-then-count-gt0, line 47 : receive-io-ensures-as-written { } io.old read.io (at_return this-call) args.buffer (option-Option-make-Some ℕ count.resul
```

## epoll_blocking_accept

source: `828733b1e43cb2ac`

```
error: computed as far as they go, the two types differ only where one has `526336` (expected) and the other has `524288` (found)
error: `welcome` has goals that its tactic doesn't prove
goal returns-then-answer-lt0, line 165 : welcome-io-ensures-as-written { } io.old accept4_no_address-answer.io (at_return this-call) args.slot args.listener arg
```

## epoll_closes_listener

source: `1f9b370654c2be2b`

```
error: computed as far as they go, the two types differ only where one has `known.client.result` (expected) and the other has `known.args.listener` (found)
```

## epoll_closes_waiting

source: `82bc7dc58f85cea2`

```
error: as printed, the two types first differ where one has `(io_after {𝓁} known.io.old known.drive.io).new` (expected), at the start, and the other has `way.cl
error: `turn` has goals that its tactic doesn't prove
goal close-else-not-drive-always, line 155 : AtEveryEvent (λ now. os-linux-close-io-always-as-written { } drive.io now this-call descriptor-else-not-drive.resul
```

## epoll_drives_empty_slot

source: `ff1d0f82ac55e58a`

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

source: `84266b75d04a155e`

```
error: expected type `◌≡◌ {A = ℕ} 1 0`, but this has type `◌≡◌ {A = ℕ} 1 1`
```

## epoll_exits_early

source: `f760a8c83b15db4a`

```
error: `needs.main-returns-then-is_empty-goal`: module `Rattle.epoll_exits_early.crate.needs` has no `main-returns-then-is_empty-goal` that can be named from he
error: record `needs.main-known-18` has no field `not-then-stopping`
error: record `needs.main-known-31` has no field `not-then-stopping`
error: record `needs.main-known-47` has no field `after-if-stopping-2` (did you mean `after-if-stopping`?) (an operator that touches a label is read as a part o
error: record `needs.main-known-60` has no field `after-if-stopping-2` (did you mean `after-if-stopping`?) (an operator that touches a label is read as a part o
error: `main` has goals that its tactic doesn't prove
goal returns-then-stopping, line 213 : main-io-ensures-as-written { } no_events loop-stopping.io (at_return this-call) 0
```

## epoll_forgets_arrivals

source: `2beafd59816f4831`

```
error: computed as far as they go, the two types differ only where one has `(known.loop-stopping.pending || known.read_news-news.result.arrived)`
```

## epoll_forgets_crowd

source: `a1e5bd7207861761`

```
error: computed as far as they go, the two types differ only where one has `known.read_news-news.result.arrived` (expected) and the other has `known.loop-stoppi
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## epoll_forgets_sigterm

source: `243f2529339b3107`

```
error: computed as far as they go, the two types differ only where one has `64` (expected) and the other has `0` (found)
```

## epoll_forgets_to_open

source: `5afe682801b5de83`

```
error: computed as far as they go, the two types are `Keeps known.args.listener known.args.epoll known.args.number record {is_open = known.args.slot.old.i…[165 
```

## epoll_gives_up_accepting

source: `8c99571f9ead5315`

```
error: as printed, the two types first differ where one has `false` (expected), right after `… known.loop-stopping.pending known.after-if-called.stopping`, and 
```

## epoll_ignores_arrival

source: `738a0190c63623f7`

```
error: `read_news` has goals that its tactic doesn't prove
goal returns, line 138 : ⟦specs.Sorts events.now count result.ready result.arrived result.called 34⟧ where events = args.events, count = args.count, result = { 
```

## epoll_ignores_news

source: `f59730905b9e41d2`

```
error: as printed, the two types first differ where one has `known.element-news-ready.value` (expected), right after `After (Taken`, and the other has `(not kno
```

## epoll_ignores_registration

source: `2ae592bf01ea11ac`

```
error: as printed, the two types first differ where one has `(io_after {𝓁} known.accept4_no_address-answer.io known.epoll_ctl_add.io).new`
error: `welcome` has goals that its tactic doesn't prove
goal start-else-epoll_ctl_add-eq0-always, line 175 : AtEveryEvent (λ now. impl-Connection-start-io-always-as-written { } epoll_ctl_add.io now this-call { old = 
```

## epoll_keeps_accepting

source: `ca408c4b99186865`

```
error: expected type `known.after-if-called.stopping ≡ true`, but this has type `Equal {𝓁} Bool known.after-if-called.stopping false`
```

## epoll_keeps_closed_slot

source: `92fd31a323a7bf44`

```
error: expected type `known.args.slot.new.is_open ≡ false`, but this has type `known.args.slot.new.is_open ≡ true`
```

## epoll_leaks_fd

source: `7c9b19f2ab2f1cb8`

```
error: `turn` has goals that its tactic doesn't prove
goal returns, line 153 : turn-io-ensures-as-written { } io.old drive.io (at_return this-call) args.slot args.ready args.crowded { }
```

## epoll_misses_call

source: `5bf913ad161ea871`

```
error: `read_news` has goals that its tactic doesn't prove
goal returns, line 138 : ⟦specs.Sorts events.now count result.ready result.arrived result.called 34⟧ where events = args.events, count = args.count, result = { 
```

## epoll_misses_first_slot

source: `1e77e4410f131179`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## epoll_misses_last_news

source: `77280a60c4cbfd21`

```
error: expected type `pos known.loop-index.index <ℤ known.args.count`, but this has type `pos known.loop-index.index +ℤ pos 1 <ℤ known.args.count`
```

## epoll_never_yields

source: `092fdbb195a65f41`

```
error: computed as far as they go, the two types differ only where one has `false` (expected) and the other has `known.loop-stopping.pending` (found)
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## epoll_reuses_open_slot

source: `5c120165caf77e66`

```
error: expected type `get_elem? (set known.loop-number.slots known.loop-number.number known.borrow-turn.new) known.loop-number.number ≡ some (?3 this_target kno
error: `record {if-again-in-One : record {is : Equal {𝓁} Bool known.loop-number.again false}; element-slots-4 : record {value : Slot-Value; is : IsItem {𝓁} Slot
error: `main` has goals that its tactic doesn't prove
goal welcome-requires, line 232 : welcome-io-requires-as-written { } turn.io this-call { old = element-slots-3.value; new = borrow-welcome.new; } in-Some.field-
```

## epoll_sleeps_long

source: `164986c5854b862a`

```
error: expected type `known.if-again.time ≡ 1000`, but this has type `Equal {𝓁} ℕ known.if-again.time 100000`
```

## epoll_sleeps_with_free_slot

source: `1d4a398276bf94e6`

```
error: expected type `known.if-again.time ≡ 0`, but this has type `Equal {𝓁} ℕ known.if-again.time 1000`
```

## epoll_stops_round

source: `309d5bf53f2e1651`

```
error: write a tuple or a record's pattern, a variable or `_` here
error: `main` has goals that its tactic doesn't prove
goal loop-stopping-preserved, line 247 : main.loop-stopping { this-call = this-call; args = args; listener = in-Some.field-0; epoll = in-Some-watch.field-0; slo
```

## epoll_stops_uncalled

source: `1e81d849df9b36da`

```
error: `read_news` has goals that its tactic doesn't prove
goal returns, line 138 : ⟦specs.Sorts events.now count result.ready result.arrived result.called 34⟧ where events = args.events, count = args.count, result = { 
```

## epoll_swaps_news

source: `5c7863e44437e970`

```
error: computed as far as they go, the two types differ only where one has `known.loop-number.number` (expected) and the other has `(31 - known.loop-number.numb
```

## epoll_waits_for_idle

source: `ba324e11a70133a3`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## epoll_wrong_event_offset

source: `ca71843a8c25f220`

```
error: as printed, the two types first differ where one has `12` (expected), right after `get_elem? known.args.events.now (known.loop-index.index *`, and the ot
```

## epoll_wrong_number

source: `f2a0c36846746d5a`

```
error: as printed, the two types differ only where one has `known.args.number` (expected), right after `Underway known.args.listener known.args.epoll`, and the 
error: computed as far as they go, the two types differ only where one has `known.args.number` (expected) and the other has `0` (found)
```

## epoll_wrong_shutdown

source: `f31a3745d2a7c2d9`

```
error: computed as far as they go, the two types differ only where one has `0` (expected) and the other has `1` (found)
```

## false_success

source: `03592817c0dcefcf`

```
error: `record {in-Ok : record {field-0 : ⊤; is : Equal {𝓁} (result-Result-Value ⊤ io-error-Error-Value) known.write_all.result (result-Result-make-Ok {𝓁} ⊤ io-
```

## files_blocks

source: `223bd9dfa9c5cc50`

```
error: as printed, the two types first differ where one has `request "openat2" (4294967196 ∷ 1 ∷ 24 ∷ []) (known.split_at.result.0.now ∷ HOW-value {𝓁} ∷ [])`
error: computed as far as they go, the two types differ only where one has `9` (expected) and the other has `1` (found)
```

## files_closes_file_twice

source: `4f30bfdd0ada2649`

```
error: computed as far as they go, the two types differ only where one has `known.close-2.io` (expected) and the other has `known.close.io` (found)
error: `fetch` has goals that its tactic doesn't prove
goal close-2-always, line 181 : AtEveryEvent (λ now. os-linux-close-io-always-as-written { } close.io now this-call file.result) (λ now. fetch-io-always-as-writ
```

## files_follows_symlinks

source: `c4ab815d922b4471`

```
error: as printed, the two types first differ where one has `request "openat2" (4294967196 ∷ 1 ∷ 24 ∷ []) (known.split_at.result.0.now ∷ HOW-value {𝓁} ∷ [])`
error: computed as far as they go, the two types differ only where one has `14` (expected) and the other has `10` (found)
```

## files_guesses_html

source: `27820b869e6f160d`

```
error: `kind_of` has goals that its tactic doesn't prove
goal returns, line 81 : ⟦result.now ≡ specs.kind_of name.now⟧ where name = args.name, result = if-ends_with.value
```

## files_hidden_files

source: `39d4727d718a674d`

```
error: `is_file_name` has goals that its tactic doesn't prove
goal returns-then-name-eq46, line 40 : ⟦result ≡ specs.is_file_name name.now⟧ where name = args.name, result = ltb 0 len-then-name-eq46.result
```

## files_hides_error

source: `8b05984dc7a04ce4`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
error: this tuple has 5 components but its type has 2 (if a component of the type is itself a product, it is written as a tuple inside the tuple: `(a , (b , c))
```

## files_leaks_on_error

source: `3c351a57a380ca7f`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-is_none, line 181 : fetch-io-ensures-as-written { } io.old read_all-found.io (at_return this-call) args.name args.contents (option-Option-make
```

## files_not_beneath

source: `f7fa003c03e0f52b`

```
error: as printed, the two types first differ where one has `request "openat2" (4294967196 ∷ 1 ∷ 24 ∷ []) (known.split_at.result.0.now ∷ HOW-value {𝓁} ∷ [])`
error: computed as far as they go, the two types differ only where one has `14` (expected) and the other has `6` (found)
```

## files_slash_in_name

source: `4fcdc41a5ac1387a`

```
error: `is_file_byte` has goals that its tactic doesn't prove
goal returns, line 33 : ⟦result ≡ specs.is_file_byte byte⟧ where byte = args.byte, result = after-if-byte.value
```

## files_swaps_close

source: `28e824bdeb110e15`

```
error: `after_size` has goals that its tactic doesn't prove
goal returns, line 121 : ⟦result.now ≡ specs.after_size stays⟧ where stays = args.stays, result = if-not-stays.value
```

## files_trusts_short_read

source: `76109d1549c41ece`

```
error: `read_all` has goals that its tactic doesn't prove
goal returns-then-count-len, line 155 : read_all-io-ensures-as-written { } io.old read.io (at_return this-call) args.file args.contents (option-Option-make-Some
```

## files_wrong_length

source: `ae4822caeec49f64`

```
error: `append_decimal` has goals that its tactic doesn't prove
goal returns-clause-adds, line 109 : ⟦take result buffer.new ≡ take count buffer.old ++ specs.decimal number⟧ where buffer = args.buffer, count = args.count, nu
```

## journal_no_newline

source: `09acad9882bee0b8`

```
error: as printed, the two types first differ where one has `32` (expected), right after `… (known.put-end-3.result + 1) (set known.borrow-put-3.new known.put-e
```

## journal_raw_escape

source: `69247ef29fa08efc`

```
error: `shown` has goals that its tactic doesn't prove
goal returns, line 34 : ⟦result ≡ specs.shown byte⟧ where byte = args.byte, result = if-byte-le126.value
```

## journal_raw_newline

source: `2c301400caea2a8b`

```
error: `shown` has goals that its tactic doesn't prove
goal returns, line 34 : ⟦result ≡ specs.shown byte⟧ where byte = args.byte, result = after-if-byte.value
```

## journal_whole_request

source: `e08686da8cd354f4`

```
error: computed as far as they go, the two types differ only where one has `13` (expected) and the other has `0` (found)
```

## journal_wrong_status

source: `eb394cdb9591cc22`

```
error: computed as far as they go, the two types differ only where one has `9` (expected) and the other has `8` (found)
```

## leak

source: `ab6a1c32098ffdfd`

```
error: as printed, the two types first differ where one has `known.borrow-receive.new` (expected), at the start, and the other has `known.respond-response.resul
```

## listener_closes_twice

source: `a937fd25448a23cb`

```
error: `impl-Connection-close` has goals that its tactic doesn't prove
goal close-2-always, line 133 : AtEveryEvent (λ now. os-linux-close-io-always-as-written { } close.io now this-call args.self.descriptor) (λ now. impl-Connectio
goal returns, line 133 : impl-Connection-close-io-ensures-as-written { } io.old close-2.io (at_return this-call) args.self { }
```

## listener_leaks_fd

source: `28afffd35179d92a`

```
error: `impl-Connection-close` has goals that its tactic doesn't prove
goal returns, line 131 : impl-Connection-close-io-ensures-as-written { } io.old io.old (at_return this-call) args.self { }
```

## listener_mixes

source: `84e393a2d8e402f1`

```
error: record `needs.impl-Connection-talk-known-15` has no field `respond`
error: as printed, the two types first differ where one has `known.respond.result.now` (expected), right after `Sent known.args.self.now.descriptor`, and the ot
```

## listener_no_deadline

source: `dab73ebcae39cfc2`

```
error: computed as far as they go, the two types differ only where one has `5` (expected) and the other has `0` (found)
error: expected type `LimitsSending known.args.self.now.descriptor it.call`, but this has type `it.call.request ≡ request "setsockopt_sndtimeo" (known.args.self
error: expected type `LimitsSending known.args.self.now.descriptor known.setsockopt_sndtimeo-sending.ensures.io.0.call`
```

## listener_no_time_limit

source: `850c7b0a4e98ddcb`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.seconds-started.result`, and the o
error: as printed, the two types differ only where one has `known.seconds-now.result` (expected), right after `is_late known.seconds-started.result`, and the ot
```

## listener_reads_on

source: `745cf108c7ada601`

```
error: record `needs.impl-Connection-receive-known-17` has no field `is_ready`
error: `needs.impl-Connection-receive-returns-then-is_ready-goal`: module `Rattle.listener_reads_on.crate.needs` has no `impl-Connection-receive-returns-then-is
error: `impl-Connection-receive` has goals that its tactic doesn't prove
goal returns-then-count-len, line 64 : impl-Connection-receive-io-ensures-as-written { } io.old read.io (at_return this-call) args.self args.buffer (option-Opti
```

## listener_restarts_clock

source: `44935d2df43984aa`

```
error: computed as far as they go, the two types differ only where one has `known.seconds-now.result` (expected) and the other has `known.loop-started.started` 
```

## listener_send_gives_up

source: `6e20d21f7cdd3299`

```
error: `impl-Connection-send` has goals that its tactic doesn't prove
goal returns-then-count-len, line 89 : impl-Connection-send-io-ensures-as-written { } io.old write.io (at_return this-call) args.self args.response { }
```

## listener_send_no_time_limit

source: `0aa1021eb0b0e870`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.seconds-started.result`, and the o
error: as printed, the two types differ only where one has `known.seconds-now.result` (expected), right after `is_late known.seconds-started.result`, and the ot
```

## listener_send_restarts_clock

source: `7f6f5c7155ea5678`

```
error: computed as far as they go, the two types differ only where one has `known.seconds-started.result` (expected) and the other has `known.loop-count.started
```

## listener_send_starts_over

source: `a8093b8656292a1b`

```
error: computed as far as they go, the two types differ only where one has `(drop known.loop-count.count known.args.response.now)` (expected) and the other has 
```

## listener_silent_timeout

source: `09f3c6797d4f0a79`

```
error: computed as far as they go, the two types are `(x : List Exchange) × (x' : Exchange) × Path (List Exchange) (x ++ x' ∷ []) (known.loop-started.…[1399 byt
```

## listener_writes_listener

source: `62b906adaae7ec73`

```
error: as printed, the two types first differ where one has `known.args.self.now.descriptor` (expected), right after `Writes`, and the other has `known.args.oth
```

## log_secretly

source: `fbbd3eacf09fbdc8`

```
error: as printed, the two types first differ where one has `known.receive-count.io` (expected), right after `WritesOn 1 known.respond-response.result.now`, and
error: as printed, the two types first differ where one has `(io_after {𝓁} (no_events {𝓁}) known.receive-count.io).new` (expected), right after `WritesOn 1 know
error: `main` has goals that its tactic doesn't prove
goal write-always, line 77 : AtEveryEvent (λ now. io-write-io-always-as-written { } receive-count.io now this-call 2 { now = (&main-string-0).now; }) (λ now. ma
```

## no_bound_check

source: `0a113e919666bb5b`

```
error: `omega`: the goal does not follow from what it read. All of that holds, and the goal fails, at `known.count.result` = 4096, `known.len.result` = 4096, `l
error: expected type `◌≡◌ {?ℓ5} {A = ?1 this_target known way} (?2 this_target known way) (?3 this_target known way)`, but this has type `known.len.result < kno
```

## no_heap_bad

source: `b21c105882c752ed`

```
error: `has_end` has goals that its tactic doesn't prove
goal with_capacity-copy-allowed, line 20 : DoesNoMore (vec-impl-Vec-T-with_capacity-allows ℕ this-call 16) (has_end-allows this-call args.input)
goal drop-allowed, line 21 : DoesNoMore (mem-drop-allows (vec-Vec-Value ℕ alloc-Global-Value) (vec-impl-Drop-for-Vec-T-A-members ℕ alloc-Global-Value (ops-impl-
```

## read_file

source: `e84fcac956e43ac0`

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

source: `ed2b1fe8062373ed`

```
error: as printed, the two types first differ where one has `known.split_at-2.result.0.now` (expected), at the start, and the other has `known.respond-response.
```

## request_any_host_value

source: `3dba1561708dc081`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 322 : ⟦result ≡ specs.take_header host length (header.name.now, header.value.now)⟧ where host = args.host, length = args.length, header = arg
```

## request_chunked

source: `bebe845f7a724b6b`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 319 : ⟦result ≡ specs.take_header host length (header.name.now, header.value.now)⟧ where host = args.host, length = args.length, header = arg
```

## request_control_bytes

source: `3094e1e0aff0069f`

```
error: `is_target` has goals that its tactic doesn't prove
goal loop-byte-preserved, line 86 : is_target.loop-byte { this-call = this-call; args = args; bytes = args.bytes; byte-iterator = borrow-next.new; byte-iterator
```

## request_empty_method

source: `633341bbcff49304`

```
error: `is_method` has goals that its tactic doesn't prove
goal returns, line 79 : ⟦result ≡ specs.is_method bytes.now⟧ where bytes = args.bytes, result = true
```

## request_exact_case

source: `34a4b28e8c73958d`

```
error: `needs.same_name-returns-then-lower-lower-goal`: module `Rattle.request_exact_case.crate.needs` has no `same_name-returns-then-lower-lower-goal` that can
error: record `needs.same_name-known-10` has no field `lower`
error: `same_name` has goals that its tactic doesn't prove
goal returns-then-one-other, line 190 : ⟦result ≡ specs.same_name one.now other.now⟧ where one = args.one, other = args.other, result = false
```

## request_first_row_only

source: `aa9c9618451ef0bb`

```
error: `stays_open` has goals that its tactic doesn't prove
goal returns-then-len-len-2, line 428 : ⟦result ≡ specs.stays_open input.now⟧ where input = args.input, result = true
```

## request_forgets_body

source: `023250b9696f4e94`

```
error: `finish` has goals that its tactic doesn't prove
goal returns, line 336 : ⟦result ≡ specs.add_to used (specs.conclude host length)⟧ where host = args.host, length = args.length, used = args.used, result = opti
```

## request_ignores_close

source: `a8b79b78ea12ed7b`

```
error: `allows_next` has goals that its tactic doesn't prove
goal returns, line 402 : ⟦result ≡ specs.allows_next (header.name.now, header.value.now)⟧ where header = args.header, result = true
```

## request_line_feed_only

source: `e308a54cb094bb92`

```
error: `parse_header` has goals that its tactic doesn't prove
goal returns, line 171 : ⟦elim result [ Some it ↦ specs.parse_header row.now ≡ Some (it.name.now, it.value.now) | None ↦ specs.parse_header row.now ≡ None ]⟧ wh
```

## request_no_host

source: `ee9573116ea6b6ee`

```
error: `finish` has goals that its tactic doesn't prove
goal returns, line 333 : ⟦result ≡ specs.add_to used (specs.conclude host length)⟧ where host = args.host, length = args.length, used = args.used, result = matc
```

## request_no_version

source: `3160335cf291c577`

```
error: `parse_line` has goals that its tactic doesn't prove
goal returns, line 111 : ⟦elim result [ Some it ↦ specs.parse_line input.now ≡ Some (it.method.now, it.target.now, it.rest.now) | None ↦ specs.parse_line input.
```

## request_out_of_bounds

source: `9deb7269c45de63e`

```
error: `is_target` has goals that its tactic doesn't prove
goal in_bounds-bytes, line 91 : 0 < (length args.bytes.now)
```

## request_overflow

source: `c531d6a6d211cc02`

```
error: `needs.content_length-returns-then-number-gt1000000000000000-goal`: module `Rattle.request_overflow.crate.needs` has no `content_length-returns-then-numb
error: `content_length` has goals that its tactic doesn't prove
goal loop-digit-preserved, line 288 : content_length.loop-digit { this-call = this-call; args = args; value = args.value; digits = word-digits.result; number = 
```

## request_query_space

source: `3e50756854df1d0d`

```
error: `is_target` has goals that its tactic doesn't prove
goal loop-byte-preserved, line 86 : is_target.loop-byte { this-call = this-call; args = args; bytes = args.bytes; byte-iterator = borrow-next.new; byte-iterator
```

## request_refuses_dash

source: `746dd826ae6da065`

```
error: `is_method` has goals that its tactic doesn't prove
goal returns-else-byte, line 76 : ⟦result ≡ specs.is_method bytes.now⟧ where bytes = args.bytes, result = false
```

## request_skips_bad_row

source: `ce2d16a535d0ff8f`

```
error: record `needs.read_headers-known-15` has no field `in-Some` (did you mean `in-None`?)
error: `read_headers` has goals that its tactic doesn't prove
goal rows-preserved-2, line 367 : read_headers.rows { this-call = this-call; args = args; input = args.input; start = args.start; rest = after-rest-2.result; us
goal rows-smaller-2, line 367 : (read_headers.rows-measure { args = { input = args.input.now; start = args.start; }; input = args.input.now; rest = after-rest-2
```

## request_space_in_name

source: `c6a81b1393e6aa46`

```
error: `is_name_byte` has goals that its tactic doesn't prove
goal returns, line 130 : ⟦result ≡ specs.is_name_byte byte⟧ where byte = args.byte, result = after-if-byte.value
```

## request_swapped

source: `7ada47995c3c4fb9`

```
error: list a lemma about the terms that it did not look into, or the instance that you need, `grind (h a)` — `grind` found no proof.
error: `parse` has goals that its tactic doesn't prove
goal returns-clause-computed, line 395 : ⟦elim result [ Some it ↦ specs.parse input.now ≡ Some (it.method.now, it.target.now, it.size) | None ↦ specs.parse inpu
```

## request_two_hosts

source: `75b18b4d0d2a9602`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 322 : ⟦result ≡ specs.take_header host length (header.name.now, header.value.now)⟧ where host = args.host, length = args.length, header = arg
```

## request_two_lengths

source: `d6b2080eba935f2f`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 322 : ⟦result ≡ specs.take_header host length (header.name.now, header.value.now)⟧ where host = args.host, length = args.length, header = arg
```

## request_unfinished

source: `49c14766ca5e9e35`

```
error: computed as far as they go, the two types differ only where one has `known.finish.result` (expected) and the other has `none` (found)
error: record `needs.read_headers-known-10` has no field `finish`
```

## request_zero_in_value

source: `f1897e74a5b08572`

```
error: `is_value` has goals that its tactic doesn't prove
goal loop-byte-preserved, line 147 : is_value.loop-byte { this-call = this-call; args = args; bytes = args.bytes; byte-iterator = borrow-next.new; byte-iterator
```

## wrong_length

source: `19c0dc8ed254c3cc`

```
error: as printed, the two types first differ where one has `pages-HOME-value {𝓁}` (expected), at the start, and the other has `home` (found)
```
