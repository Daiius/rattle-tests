# 壊した版の検査結果

check.sh が書き出す（手で直さない）。

## answers_any_method

source: `02596a738df72193`、Rattle: `2d965fc88`

```
error: `for_get` has goals that its tactic doesn't prove
goal returns, line 94 : ⟦result.now ≡ specs.for_get stays input.now method.now page.now⟧ where stays = args.stays, input = args.input, method = args.method, pag
```

## answers_any_name

source: `bfc1232c87db9534`、Rattle: `2d965fc88`

```
error: `named` has goals that its tactic doesn't prove
goal returns, line 235 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.named path.now with_body⟧ where path = args.path, with_body = ar
```

## answers_blames_headers

source: `696e12b237c04402`、Rattle: `2d965fc88`

```
error: `respond` has goals that its tactic doesn't prove
goal returns-then-not-has_end, line 218 : ⟦result.now ≡ specs.respond stays input.now⟧ where stays = args.stays, input = args.input, result = for_head.result
```

## answers_cuts_at_percent

source: `9d23427a2a1b8d9d`、Rattle: `2d965fc88`

```
error: record `needs.decoded-known-20` has no field `split_at` (did you mean `split_at-2`?)
error: `decoded` has goals that its tactic doesn't prove
goal returns-else-unescape, line 177 : ⟦result.now ≡ specs.decoded path.now⟧ where path = args.path, result = split_at.result.0
```

## answers_cuts_large_file

source: `6f1db81a5bd69f80`、Rattle: `2d965fc88`

```
error: `file_response` has goals that its tactic doesn't prove
goal returns-in-Some, line 288 : ⟦result.now ≡ specs.file_response stays input.now name.now with_body (specs.found_in found contents.now)⟧ where stays = args.st
goal returns, line 294 : ⟦result.now ≡ specs.file_response stays input.now name.now with_body (specs.found_in found contents.now)⟧ where stays = args.stays, inp
```

## answers_early

source: `5f99e29b54bf0558`、Rattle: `2d965fc88`

```
error: `has_end` has goals that its tactic doesn't prove
goal returns-then-starts_with, line 25 : ⟦result ≡ specs.has_end input.now⟧ where input = args.input, result = true
```

## answers_eats_two

source: `9d89df081423c3a5`、Rattle: `2d965fc88`

```
error: as printed, the two types differ only where one has `2` (expected), right after `decode known.loop-rest.rest.now ≡ put way.in-Some.field-0 (decode (drop`
```

## answers_file_for_post

source: `b2fe8386580de6e2`、Rattle: `2d965fc88`

```
error: `wanted` has goals that its tactic doesn't prove
goal returns, line 258 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.wanted input.now⟧ where input = args.input, result = after-if-si
```

## answers_file_head_body

source: `67e91bfc46b0c12a`、Rattle: `2d965fc88`

```
error: `wanted` has goals that its tactic doesn't prove
goal returns, line 258 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.wanted input.now⟧ where input = args.input, result = after-if-si
```

## answers_forgets_high

source: `13c0584449a8eadf`、Rattle: `2d965fc88`

```
error: `unescape` has goals that its tactic doesn't prove
goal returns, line 161 : ⟦specs.Unescapes rest.now result⟧ where rest = args.rest, result = option-Option-make-Some ℕ (in-Some.field-0 + in-Some-digit.field-0)
```

## answers_forgets_to_say

source: `4e60176ad4fd32f1`、Rattle: `2d965fc88`

```
error: `route` has goals that its tactic doesn't prove
goal returns, line 109 : ⟦result.now ≡ specs.route stays input.now method.now path.now⟧ where stays = args.stays, input = args.input, method = args.method, path
```

## answers_head_cut_short

source: `42dbf94522edb032`、Rattle: `2d965fc88`

```
error: as printed, the two types differ only where one has `2` (expected), right after `take (known.loop-count.count +`, and the other has `4` (found)
```

## answers_head_with_body

source: `2ba1ddb63bed2cad`、Rattle: `2d965fc88`

```
error: `reply` has goals that its tactic doesn't prove
goal returns, line 127 : ⟦result.now ≡ specs.reply stays input.now size method.now path.now⟧ where stays = args.stays, input = args.input, size = args.size, met
```

## answers_hides_health

source: `2c18c3c070bc4504`、Rattle: `2d965fc88`

```
error: `wanted` has goals that its tactic doesn't prove
goal returns, line 258 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.wanted input.now⟧ where input = args.input, result = if-size-gt4
```

## answers_ignores_body

source: `1dfe8313e936a407`、Rattle: `2d965fc88`

```
error: `is_ready` has goals that its tactic doesn't prove
goal returns, line 307 : ⟦result ≡ specs.is_ready input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_ignores_conditions

source: `ba7b7213684ceecb`、Rattle: `2d965fc88`

```
error: `file_response` has goals that its tactic doesn't prove
goal returns, line 294 : ⟦result.now ≡ specs.file_response stays input.now name.now with_body (specs.found_in found contents.now)⟧ where stays = args.stays, inp
```

## answers_ignores_if_match

source: `7ac4b4290a00c92a`、Rattle: `2d965fc88`

```
error: `checked` has goals that its tactic doesn't prove
goal returns, line 78 : ⟦elim result [ Some it ↦ Some it.now | None ↦ None ] ≡ specs.checked stays input.now with_body⟧ where stays = args.stays, input = args.i
```

## answers_keeps_query

source: `3e6010c652b213f2`、Rattle: `2d965fc88`

```
error: `respond` has goals that its tactic doesn't prove
goal returns, line 224 : ⟦result.now ≡ specs.respond stays input.now⟧ where stays = args.stays, input = args.input, result = match-parse.value-2
```

## answers_no_limit

source: `7e3046d953ad35d0`、Rattle: `2d965fc88`

```
error: `full_reply` has goals that its tactic doesn't prove
goal returns, line 116 : ⟦result.now ≡ specs.full_reply stays input.now size method.now path.now⟧ where stays = args.stays, input = args.input, size = args.size
```

## answers_raw_path

source: `231ec72e9b2c6a32`、Rattle: `2d965fc88`

```
error: `respond` has goals that its tactic doesn't prove
goal returns, line 224 : ⟦result.now ≡ specs.respond stays input.now⟧ where stays = args.stays, input = args.input, result = match-parse.value-2
```

## answers_refuses_with_body

source: `34ab75890071f256`、Rattle: `2d965fc88`

```
error: `for_head` has goals that its tactic doesn't prove
goal returns, line 57 : ⟦result.now ≡ specs.for_head input.now page.now⟧ where input = args.input, page = args.page, result = args.page
```

## answers_stays_anyway

source: `4473218eed153f70`、Rattle: `2d965fc88`

```
error: `persists` has goals that its tactic doesn't prove
goal returns, line 320 : ⟦result ≡ specs.persists input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_stays_with_rest

source: `a239876b992afec8`、Rattle: `2d965fc88`

```
error: `persists` has goals that its tactic doesn't prove
goal returns, line 320 : ⟦result ≡ specs.persists input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_takes_empty_tag

source: `d73a2d5407c14b64`、Rattle: `2d965fc88`

```
error: `checked` has goals that its tactic doesn't prove
goal returns, line 78 : ⟦elim result [ Some it ↦ Some it.now | None ↦ None ] ≡ specs.checked stays input.now with_body⟧ where stays = args.stays, input = args.i
```

## answers_waits_expecting

source: `5632cc566b4d97c3`、Rattle: `2d965fc88`

```
error: `is_ready` has goals that its tactic doesn't prove
goal returns, line 307 : ⟦result ≡ specs.is_ready input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_waits_for_large

source: `89dd98b0e8994967`、Rattle: `2d965fc88`

```
error: `is_ready` has goals that its tactic doesn't prove
goal returns, line 307 : ⟦result ≡ specs.is_ready input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_whole_buffer

source: `fb4b1382f3072460`、Rattle: `2d965fc88`

```
error: `file_response` has goals that its tactic doesn't prove
goal returns, line 294 : ⟦result.now ≡ specs.file_response stays input.now name.now with_body (specs.found_in found contents.now)⟧ where stays = args.stays, inp
```

## answers_wrong_hex

source: `50e738e1eecc4fe9`、Rattle: `2d965fc88`

```
error: `digit` has goals that its tactic doesn't prove
goal returns, line 144 : ⟦result ≡ specs.digit byte⟧ where byte = args.byte, result = after-if-byte.value
goal returns-clause-small, line 144 : ⟦(it : ℕ) → result ≡ Some it → it < 16⟧ where result = after-if-byte.value
```

## asks_any_write

source: `21e23d9557aa29a2`、Rattle: `2d965fc88`

```
error: `asked` has goals that its tactic doesn't prove
goal returns, line 83 : ⟦result ≡ specs.asked input.now⟧ where input = args.input, result = option-Option-make-Some Ask-Value match-spot.value
```

## asks_empty_for_chunks

source: `0e0607086bf92ad4`、Rattle: `2d965fc88`

```
error: `adding` has goals that its tactic doesn't prove
goal returns-else-words, line 50 : ⟦result ≡ specs.adding (elim words [ Some it ↦ Some it.now | None ↦ None ])⟧ where words = args.words, result = Ask-make-Add 
```

## asks_half_body

source: `a3f5247890b18f17`、Rattle: `2d965fc88`

```
error: `asked` has goals that its tactic doesn't prove
goal body-requires, line 74 : ⟦size ≤ length input.now⟧ where input = args.input, size = in-Some.field-0.size
goal returns, line 81 : ⟦result ≡ specs.asked input.now⟧ where input = args.input, result = option-Option-make-Some Ask-Value match-spot.value
```

## asks_head_adds

source: `646519bea58cc120`、Rattle: `2d965fc88`

```
error: `reads` has goals that its tactic doesn't prove
goal returns, line 43 : ⟦result ≡ specs.reads method.now⟧ where method = args.method, result = eq.result
```

## asks_near_path

source: `ae7389c9ef24cebd`、Rattle: `2d965fc88`

```
error: `spot_of` has goals that its tactic doesn't prove
goal returns, line 37 : ⟦result ≡ specs.spot_of path.now⟧ where path = args.path, result = match-read_decimal.value
```

## asks_raw_path

source: `7778ee8b3db417fa`、Rattle: `2d965fc88`

```
error: `asked` has goals that its tactic doesn't prove
goal returns-else-spot_of, line 69 : ⟦result ≡ specs.asked input.now⟧ where input = args.input, result = option-Option-make-None Ask-Value
goal returns, line 83 : ⟦result ≡ specs.asked input.now⟧ where input = args.input, result = option-Option-make-Some Ask-Value match-spot.value
```

## asks_zero_for_bad

source: `7edf6f18ea8f8750`、Rattle: `2d965fc88`

```
error: `spot_of` has goals that its tactic doesn't prove
goal returns, line 37 : ⟦result ≡ specs.spot_of path.now⟧ where path = args.path, result = match-read_decimal.value
```

## clock_long_time_limit

source: `6f544fc49a84910a`、Rattle: `2d965fc88`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 36 : ⟦result ≡ specs.is_late started now⟧ where started = args.started, now = args.now, result = after-if-now-started.value
```

## clock_trusts_broken_clock

source: `731a38174390f479`、Rattle: `2d965fc88`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns-else-now, line 34 : ⟦result ≡ specs.is_late started now⟧ where started = args.started, now = args.now, result = false
```

## clock_wall_clock

source: `7147a8a122f5bb9a`、Rattle: `2d965fc88`

```
error: `seconds` has goals that its tactic doesn't prove
goal clock_gettime-answer-always, line 18 : AtEveryEvent (λ now. os-linux-clock_gettime-io-always-as-written { } io.old now this-call 0 { old = replicate 16 0; 
goal returns-then-answer-ne0, line 20 : seconds-io-ensures-as-written { } io.old clock_gettime-answer.io (at_return this-call) (option-Option-make-None ℕ)
goal returns, line 23 : seconds-io-ensures-as-written { } io.old clock_gettime-answer.io (at_return this-call) (option-Option-make-Some ℕ from_le_bytes.result)
```

## connection_answers_unasked

source: `e8c05e38ee3ea087`、Rattle: `2d965fc88`

```
error: expected type `known.args.self.old.served ≤ 0`, but this has type `known.args.self.old.count ≤ 0` — `omega` may prove what is wanted; `omega h` also read
error: expected type `0 < known.args.self.old.served`, but this has type `0 < known.args.self.old.count` — `omega` may prove what is wanted; `omega h` also read
```

## connection_closes_when_blocked

source: `fda1cd9d2c12a875`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two types differ, and at least one is too long to quote (over 4096 bytes)
error: this λ is checked against `Unit {0}`, which is not a function or extension (path) type
```

## connection_endless_requests

source: `c746c43bd9cf74cc`、Rattle: `2d965fc88`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## connection_forgets_served

source: `caee93e3f5cea919`、Rattle: `2d965fc88`

```
error: `needs.impl-Connection-drive-overflow_add-served-goal`: module `Rattle.connection_forgets_served.crate.needs` has no `impl-Connection-drive-overflow_add-
error: as printed, the two types first differ where one has `(known.if-sending.self.served + 1)` (expected), right after `Round`, and the other has `known.if-se
error: as printed, the two types agree until one ends (found), and the other goes on with `+ 1` (expected)
```

## connection_ignores_conditions

source: `39a06ae31fa437f9`、Rattle: `2d965fc88`

```
error: as printed, the two sides differ only where one has `(static_value (λ declarations. ref_source (empty_list {𝓁, 0} {A = ℕ}) (array_source (unsigned_…[65 b
```

## connection_keeps_not_trying

source: `96a972e0c9c935c2`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two types differ only where one has `known.args.ready` (expected) and the other has `true` (found), in 2 places
```

## connection_keeps_old_clock

source: `59186592a365305f`、Rattle: `2d965fc88`

```
error: `impl-Connection-reply` has goals that its tactic doesn't prove
goal returns, line 132 : impl-Connection-reply-io-ensures-as-written { } io.old io.old (at_return this-call) args.self args.size args.stays { }
```

## connection_keeps_old_count

source: `9dd34804a30be388`、Rattle: `2d965fc88`

```
error: `omega`: the goal does not follow from what it read. All of that holds, and the goal fails, at `known.args.self.old.count` = 4096. It read 8 hypotheses a
error: as printed, the two types differ only where one has `(take known.args.self.old.count known.args.self.old.input)` (expected), right after `Transfers known
error: as printed, the two types differ only where one has `false` (expected), right after `is_ready (take known.args.self.old.count known.args.self.old.input) 
```

## connection_late_with_body

source: `23139a0d9430fd89`、Rattle: `2d965fc88`

```
error: as printed, the two types differ only where one has `known.args.self.old.count` (expected), right after `take known.args.self.new.size known.args.self.ne
```

## connection_logs_error_as_whole

source: `f20f5116426ce837`、Rattle: `2d965fc88`

```
error: as printed, the two types differ only where one has `known.note-then-is_late.io` (expected), right after `known.io.old ++ known.seconds-now.ensures.io.0 
error: `impl-Connection-send` has goals that its tactic doesn't prove
goal note-then-is_late-always, line 197 : AtEveryEvent (λ now. impl-Connection-note-io-always-as-written { } seconds-now.io now this-call { now = args.self.old;
```

## connection_logs_nothing_asked

source: `529f009f707e94f6`、Rattle: `2d965fc88`

```
error: `impl-Connection-reply` has goals that its tactic doesn't prove
goal returns, line 133 : impl-Connection-reply-io-ensures-as-written { } io.old seconds-started.io (at_return this-call) args.self args.size args.stays { }
```

## connection_logs_to_client

source: `3a593ca6822f968c`、Rattle: `2d965fc88`

```
error: `impl-Connection-note` has goals that its tactic doesn't prove
goal write-always, line 180 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call args.self.now.descriptor split_at.result.0) (λ now. im
goal returns, line 180 : impl-Connection-note-io-ensures-as-written { } io.old write.io (at_return this-call) args.self { }
```

## connection_logs_too_little

source: `23103af5f489da8e`、Rattle: `2d965fc88`

```
error: `impl-Connection-note` has goals that its tactic doesn't prove
goal write-always, line 180 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call 1 split_at.result.0) (λ now. impl-Connection-note-io-a
goal returns, line 180 : impl-Connection-note-io-ensures-as-written { } io.old write.io (at_return this-call) args.self { }
```

## connection_logs_twice

source: `77fd9b6ab8ce993f`、Rattle: `2d965fc88`

```
error: as printed, the two types differ only where one has `known.note-then-count-size.io` (expected), right after `known.io.old ++ known.note.ensures.io.0 ∷ []
error: `impl-Connection-send` has goals that its tactic doesn't prove
goal note-then-count-size-always, line 193 : AtEveryEvent (λ now. impl-Connection-note-io-always-as-written { } note.io now this-call { now = args.self.old; }) 
```

## connection_never_yields

source: `133412f863298ed4`、Rattle: `2d965fc88`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## connection_no_time_limit

source: `b236ce4dfcdf5035`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.args.self.old.started`, and the ot
```

## connection_reports_wait_as_over

source: `e35f13f079b45d12`、Rattle: `2d965fc88`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
error: expected type `Driven known.args.ready known.args.self.old known.args.self.new known.after-if-crowded.value (transport {A = After (Moves known.args.ready
```

## connection_send_gives_up

source: `b02d27f8b4e3df4e`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two types differ, and at least one is too long to quote (over 4096 bytes)
```

## connection_send_no_time_limit

source: `691fda0b707a33fa`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.args.self.old.started`, and the ot
```

## connection_sends_from_start

source: `4bb5079044d1e763`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `0` (expected), right after `drop`, and the other has `known.args.self.old.count` (found)
```

## connection_sends_whole_page

source: `61b05ae25707df82`、Rattle: `2d965fc88`

```
error: `impl-Connection-reply` has goals that its tactic doesn't prove
goal returns, line 133 : impl-Connection-reply-io-ensures-as-written { } io.old seconds-started.io (at_return this-call) args.self args.size args.stays { }
```

## connection_stays_anyway

source: `2552967f1aab0de0`、Rattle: `2d965fc88`

```
error: expected type `persists known.split_at-input.result.0.now ≡ ?1 this_target known way`, but this has type `true ≡ true`
error: expected type `persists known.split_at-input.result.0.now ≡ ?1 this_target known arm way`, but this has type `true ≡ true`
```

## connection_swaps_done

source: `5bd34c27a524ca3e`、Rattle: `2d965fc88`

```
error: this tuple has 3 components but its type has 2 (if a component of the type is itself a product, it is written as a tuple inside the tuple: `(a , (b , c))
error: expected type `Unit {0}`, but this has type `known.args.self.old.served < 99` — one side (expected) is shown computed, as a hole's goal is
```

## connection_waits_after_end

source: `86bc59c0d66dc310`、Rattle: `2d965fc88`

```
error: a tuple is checked against `Pausing known.args.self.new (calls ++ known.seconds-now.ensures.io.0 ∷ known.read.ensures.io.0.call ∷ [])`, which is not a `×
error: expected type `Tried known.args.ready known.args.self.old.served known.args.self.old.descriptor (Step-make-Wait {𝓁}) (known.seconds-now.ensures.io.0 ∷ kn
```

## connection_waits_after_error

source: `ddba0ae05a8b454a`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two types differ, and at least one is too long to quote (over 4096 bytes)
error: this λ is checked against `Unit {0}`, which is not a function or extension (path) type
```

## connection_waits_before_writing

source: `6a5c532bd49ff9f2`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `Pausing` (expected), at the start, and the other has `Holds` (found)
error: expected type `Tried known.args.ready known.args.self.old.served known.args.self.old.descriptor (Step-make-Wait {𝓁}) (known.seconds-now.ensures.io.0 ∷ kn
```

## connection_yields_busy

source: `26f50d59f49f0d61`、Rattle: `2d965fc88`

```
error: `impl-Connection-is_idle` has goals that its tactic doesn't prove
goal returns, line 216 : ⟦result ≡ specs.is_idle self.now⟧ where self = args.self, result = after-if-count-eq0.value
```

## dates_always_past

source: `8db18b028239aba4`、Rattle: `2d965fc88`

```
error: `full_year` has goals that its tactic doesn't prove
goal returns, line 194 : ⟦result ≡ specs.full_year this_year year⟧ where this_year = args.this_year, year = args.year, result = ((args.this_year / 100) * 100) +
```

## dates_any_weekday

source: `a55d3647e5a70f86`、Rattle: `2d965fc88`

```
error: `needs.fixed-returns-then-not-same-goal`: module `Rattle.dates_any_weekday.crate.needs` has no `fixed-returns-then-not-same-goal` that can be named from 
error: record `needs.fixed-known-21` has no field `if-not-same`
error: `fixed` has goals that its tactic doesn't prove
goal returns-then-seconds-ge253402300800, line 172 : ⟦result ≡ specs.fixed value.now⟧ where value = args.value, result = option-Option-make-None ℕ
```

## dates_copies_short

source: `604dcd371965acdd`、Rattle: `2d965fc88`

```
error: check the values shown by hand: change the goal if they break it, or list a lemma that rules them out; list the hypothesis that the call needs, or take `
```

## dates_date_first

source: `1a89831aec0bdf46`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `0` (expected), right after `take`, and the other has `known.args.size` (found)
```

## dates_day_from_zero

source: `22313e8c0993c1e5`、Rattle: `2d965fc88`

```
error: `needs.date-overflow_add-d-goal`: module `Rattle.dates_day_from_zero.crate.needs` has no `date-overflow_add-d-goal` that can be named from here (did you 
error: as printed, the two types first differ where one has `known.day_in-year.result.2` (expected), right after `two`, and the other has `(known.day_in-year.re
```

## dates_julian

source: `88cb68c408ec8315`、Rattle: `2d965fc88`

```
error: `is_leap` has goals that its tactic doesn't prove
goal returns, line 16 : ⟦result ≡ specs.is_leap year⟧ where year = args.year, result = eqb (args.year % 4) 0
```

## dates_leaves_gap

source: `f0c89b737febc720`、Rattle: `2d965fc88`

```
error: check the values shown by hand: change the goal if they break it, or list a lemma that rules them out; list the hypothesis that the call needs, or take `
```

## dates_only_new

source: `d8bf02253bdcf0cf`、Rattle: `2d965fc88`

```
error: `needs.read_date-returns-then-not-is_850-goal`: module `Rattle.dates_only_new.crate.needs` has no `read_date-returns-then-not-is_850-goal` that can be na
error: record `needs.read_date-known-31` has no field `if-not-is_850` (an operator that touches a label is read as a part of it)
error: `read_date` has goals that its tactic doesn't prove
goal returns-then, line 246 : ⟦result ≡ specs.read_date now value.now⟧ where now = args.now, value = args.value, result = option-Option-make-None ℕ
```

## dates_short_input

source: `2cc0fb89e92c53e7`、Rattle: `2d965fc88`

```
error: `needs.read_date-returns-then-value-eq44-goal`: module `Rattle.dates_short_input.crate.needs` has no `read_date-returns-then-value-eq44-goal` that can be
error: record `needs.read_date-known-23` has no field `not-then-len-eq29` (did you mean `not-then-len-eq24`?)
error: `read_date` has goals that its tactic doesn't prove
goal in_bounds-value, line 231 : 3 < (length args.value.now)
goal returns-then-len-eq29, line 234 : ⟦result ≡ specs.read_date now value.now⟧ where now = args.now, value = args.value, result = fixed.result
```

## dates_wrong_weekday

source: `f41926576b5ffe87`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `Rattle.dates_wrong_weekday.specs.Spelling.third (static_value (λ declarations. ref_source (empty_li
```

## epoll_forgets_sigterm

source: `f54b0ea43b7beef0`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two types differ only where one has `64` (expected) and the other has `0` (found)
```

## epoll_ignores_registration

source: `5807a45afa3c56a5`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `(io_after {𝓁} known.accept4_no_address-answer.io known.epoll_ctl_add.io).new`
error: `welcome` has goals that its tactic doesn't prove
goal start-else-epoll_ctl_add-eq0-always, line 175 : AtEveryEvent (λ now. impl-Connection-start-io-always-as-written { } epoll_ctl_add.io now this-call { old = 
```

## epoll_leaks_fd

source: `054e3b7c536c5b67`、Rattle: `2d965fc88`

```
error: `turn` has goals that its tactic doesn't prove
goal returns, line 153 : turn-io-ensures-as-written { } io.old drive.io (at_return this-call) args.slot args.ready args.crowded { }
```

## epoll_misreads_check

source: `b2aa0a75f536036f`、Rattle: `2d965fc88`

```
error: `is_queued` has goals that its tactic doesn't prove
goal returns, line 187 : is_queued-io-ensures-as-written { } io.old poll.io (at_return this-call) args.listener (integer_eq poll.result (pos 0))
```

## epoll_misses_first_slot

source: `7960b3715ddb203f`、Rattle: `2d965fc88`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## epoll_never_yields

source: `9f6ba9654b6df01d`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two types differ only where one has `false` (expected) and the other has `known.loop-stopping.pending` (found)
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## epoll_sleeps_with_free_slot

source: `ddc3947c9a54c0f8`、Rattle: `2d965fc88`

```
error: expected type `known.if-again.time ≡ 0`, but this has type `Equal {𝓁} ℕ known.if-again.time 1000`
```

## epoll_stops_uncalled

source: `ec0094ba440b122e`、Rattle: `2d965fc88`

```
error: `read_news` has goals that its tactic doesn't prove
goal returns, line 138 : ⟦specs.Sorts events.now count result.ready result.arrived result.called 34⟧ where events = args.events, count = args.count, result = { 
```

## epoll_wrong_event_offset

source: `9b21cd0ef5fd3a2b`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `12` (expected), right after `get_elem? known.args.events.now (known.loop-index.index *`, and the ot
```

## files_blocks

source: `017ce5cc8bacee8c`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `request "openat2" (4294967196 ∷ 1 ∷ 24 ∷ []) (known.split_at.result.0.now ∷ HOW-value {𝓁} ∷ [])`
error: computed as far as they go, the two types differ only where one has `9` (expected) and the other has `1` (found)
```

## files_closes_file_twice

source: `103e16202fbed57b`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two types differ only where one has `known.close-2.io` (expected) and the other has `known.close.io` (found)
error: `fetch` has goals that its tactic doesn't prove
goal close-2-always, line 351 : AtEveryEvent (λ now. os-linux-close-io-always-as-written { } close.io now this-call file.result) (λ now. fetch-io-always-as-writ
```

## files_drops_last_byte

source: `77e023839d545db2`、Rattle: `2d965fc88`

```
error: list a lemma about the terms that it did not look into, or the instance that you need, `grind (h a)` — `grind` found no proof.
error: `locate` has goals that its tactic doesn't prove
goal returns, line 268 : ⟦result ≡ specs.located size asked⟧ where size = args.size, asked = args.asked, result = match-asked.value
```

## files_follows_symlinks

source: `4cff4bc27627498e`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `request "openat2" (4294967196 ∷ 1 ∷ 24 ∷ []) (known.split_at.result.0.now ∷ HOW-value {𝓁} ∷ [])`
error: computed as far as they go, the two types differ only where one has `14` (expected) and the other has `10` (found)
```

## files_guesses_html

source: `b957ae0b924b43ab`、Rattle: `2d965fc88`

```
error: `kind_of` has goals that its tactic doesn't prove
goal returns, line 81 : ⟦result.now ≡ specs.kind_of name.now⟧ where name = args.name, result = if-ends_with.value
```

## files_hidden_files

source: `e5802cf47932819d`、Rattle: `2d965fc88`

```
error: `is_file_name` has goals that its tactic doesn't prove
goal returns-then-name-eq46, line 40 : ⟦result ≡ specs.is_file_name name.now⟧ where name = args.name, result = ltb 0 len-then-name-eq46.result
```

## files_hides_error

source: `aa43c41a558b8782`、Rattle: `2d965fc88`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
error: this tuple has 5 components but its type has 2 (if a component of the type is itself a product, it is written as a tuple inside the tuple: `(a , (b , c))
```

## files_keeps_without_asking

source: `e8c870773c14d094`、Rattle: `2d965fc88`

```
error: `after_tag` has goals that its tactic doesn't prove
goal returns, line 203 : ⟦result.now ≡ specs.after_tag stays⟧ where stays = args.stays, result = if-stays.value
```

## files_leaks_on_error

source: `eb4abb8a978c4bf2`、Rattle: `2d965fc88`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-is_none, line 351 : fetch-io-ensures-as-written { } io.old read_all-found.io (at_return this-call) args.name args.contents (option-Option-make
```

## files_misplaces_part

source: `89a2aa36b38f2691`、Rattle: `2d965fc88`

```
error: as printed, the two types differ only where one has `decimal known.args.stop ≡ ?1 this_target known` (expected), right after `take known.append-count-2.r
```

## files_not_beneath

source: `25375cdd47c9fbe7`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `request "openat2" (4294967196 ∷ 1 ∷ 24 ∷ []) (known.split_at.result.0.now ∷ HOW-value {𝓁} ∷ [])`
error: computed as far as they go, the two types differ only where one has `14` (expected) and the other has `6` (found)
```

## files_partial_as_whole

source: `34f060f91c19f4b5`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `PLAIN-value {𝓁}` (expected), at the start, and the other has `before_partial_kind` (found)
```

## files_sends_from_start

source: `1771f5d2675d0c26`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `PARTIAL-value {𝓁}` (expected), at the start, and the other has `before_partial_kind` (found)
```

## files_short_tag

source: `22b6aa3e64326d19`、Rattle: `2d965fc88`

```
error: expected type `0 < known.loop-at.at`, but this has type `1 < known.loop-at.at`
error: `append_hex` has goals that its tactic doesn't prove
goal returns-clause-adds, line 179 : ⟦take result buffer.new ≡ take count buffer.old ++ specs.hex 16 value⟧ where buffer = args.buffer, count = args.count, valu
```

## files_slash_in_name

source: `a33e697e04183cc8`、Rattle: `2d965fc88`

```
error: `is_file_byte` has goals that its tactic doesn't prove
goal returns, line 33 : ⟦result ≡ specs.is_file_byte byte⟧ where byte = args.byte, result = after-if-byte.value
```

## files_swaps_close

source: `8163fbc1a016d371`、Rattle: `2d965fc88`

```
error: `after_size` has goals that its tactic doesn't prove
goal returns, line 121 : ⟦result.now ≡ specs.after_size stays⟧ where stays = args.stays, result = if-not-stays.value
```

## files_swaps_times

source: `9d92161bbe28ab5d`、Rattle: `2d965fc88`

```
error: `write_tag` has goals that its tactic doesn't prove
goal returns, line 191 : ⟦place.new ≡ specs.tag_of size seconds nanoseconds⟧ where place = args.place, size = args.size, seconds = args.seconds, nanoseconds = a
```

## files_trusts_short_read

source: `f5880aa343ac97ac`、Rattle: `2d965fc88`

```
error: `read_all` has goals that its tactic doesn't prove
goal returns-then-count-len, line 325 : read_all-io-ensures-as-written { } io.old read.io (at_return this-call) args.file args.contents (option-Option-make-Some
```

## files_unmodified_as_ok

source: `0fcf7c2693dbab9d`、Rattle: `2d965fc88`

```
error: `build_unmodified` has goals that its tactic doesn't prove
goal returns, line 237 : ⟦take result page.new ≡ specs.not_modified tag.now stays⟧ where page = args.page, tag = args.tag, stays = args.stays, result = append_t
```

## files_whole_length

source: `1c67fcd46f64e759`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two values differ only where one has `known.len` (found) and the other has `known.len-2` (required), in 9 places
```

## files_wrong_length

source: `039742e97cc6228a`、Rattle: `2d965fc88`

```
error: `append_decimal` has goals that its tactic doesn't prove
goal returns-clause-adds, line 109 : ⟦take result buffer.new ≡ take count buffer.old ++ specs.decimal number⟧ where buffer = args.buffer, count = args.count, nu
```

## journal_no_newline

source: `02b74e75a876b58f`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `32` (expected), right after `… (known.put-end-3.result + 1) (set known.borrow-put-3.new known.put-e
```

## journal_raw_escape

source: `4ca98bd63ef3aaba`、Rattle: `2d965fc88`

```
error: `shown` has goals that its tactic doesn't prove
goal returns, line 34 : ⟦result ≡ specs.shown byte⟧ where byte = args.byte, result = if-byte-le126.value
```

## journal_raw_newline

source: `40f5e905c780848b`、Rattle: `2d965fc88`

```
error: `shown` has goals that its tactic doesn't prove
goal returns, line 34 : ⟦result ≡ specs.shown byte⟧ where byte = args.byte, result = after-if-byte.value
```

## journal_whole_request

source: `2f4512505e69637e`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two types differ only where one has `13` (expected) and the other has `0` (found)
```

## journal_wrong_status

source: `c80dcfc89721d776`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two types differ only where one has `9` (expected) and the other has `8` (found)
```

## notes_counts_all

source: `fd3b20df00ec3d38`、Rattle: `2d965fc88`

```
error: `count` has goals that its tactic doesn't prove
goal loop-note-preserved, line 90 : count.loop-note { this-call = this-call; args = args; user = args.user; notes = args.notes; n = if-user-user.n; note-iterato
```

## notes_finds_any

source: `d6c5e55ea616a719`、Rattle: `2d965fc88`

```
error: `find` has goals that its tactic doesn't prove
goal returns-then-left-eq0, line 106 : ⟦result ≡ specs.at (specs.view user notes.now) place⟧ where user = args.user, notes = args.notes, place = args.place, res
goal loop-note-preserved, line 103 : find.loop-note { this-call = this-call; args = args; user = args.user; notes = args.notes; place = args.place; left = if-us
```

## notes_forgets

source: `fcb33ee7fb69a18b`、Rattle: `2d965fc88`

```
error: `add` has goals that its tactic doesn't prove
goal returns-clause-keeps, line 125 : ⟦notes.new ≡ specs.added user words notes.old⟧ where user = args.user, notes = args.notes, words = args.words
```

## notes_greets_strangers

source: `43518a948495d1f6`、Rattle: `2d965fc88`

```
error: `respond` has goals that its tactic doesn't prove
goal returns-else-caller-clause-says, line 135 : ⟦result ≡ specs.answer caller notes.old ask⟧ where caller = args.caller, notes = args.notes, ask = args.ask, re
```

## notes_lists_all

source: `b2ade10d835d190b`、Rattle: `2d965fc88`

```
error: `view` has goals that its tactic doesn't prove
goal loop-note-preserved, line 77 : view.loop-note { this-call = this-call; args = args; user = args.user; notes = args.notes; mine = if-user-user.mine; note-it
```

## notes_no_limit

source: `ae55b897a7049f15`、Rattle: `2d965fc88`

```
error: `add` has goals that its tactic doesn't prove
goal returns-clause-says, line 126 : ⟦result ≡ specs.said words (specs.view user notes.old)⟧ where user = args.user, notes = args.notes, words = args.words, res
goal returns-clause-keeps, line 126 : ⟦notes.new ≡ specs.added user words notes.old⟧ where user = args.user, notes = args.notes, words = args.words
```

## notes_prefix_token

source: `6e121b51fa9590b3`、Rattle: `2d965fc88`

```
error: `holder` has goals that its tactic doesn't prove
goal returns-then-starts_with, line 66 : ⟦result ≡ specs.holder keys.now sent.now⟧ where keys = args.keys, sent = args.sent, result = option-Option-make-Some ℕ 
goal loop-key-preserved, line 64 : holder.loop-key { this-call = this-call; args = args; keys = args.keys; sent = args.sent; key-iterator = borrow-next.new; key
```

## notes_shares_limit

source: `8128ee6ef9753601`、Rattle: `2d965fc88`

```
error: `add` has goals that its tactic doesn't prove
goal returns-then-len-ge100-clause-says, line 123 : ⟦result ≡ specs.said words (specs.view user notes.old)⟧ where user = args.user, notes = args.notes, words = 
goal returns-then-len-ge100-clause-keeps, line 123 : ⟦notes.new ≡ specs.added user words notes.old⟧ where user = args.user, notes = args.notes, words = args.wor
goal returns-clause-says, line 126 : ⟦result ≡ specs.said words (specs.view user notes.old)⟧ where user = args.user, notes = args.notes, words = args.words, res
goal returns-clause-keeps, line 126 : ⟦notes.new ≡ specs.added user words notes.old⟧ where user = args.user, notes = args.notes, words = args.words
```

## notes_too_long

source: `3afd3655f4c9ecf2`、Rattle: `2d965fc88`

```
error: `add` has goals that its tactic doesn't prove
goal returns-then-place-ge100-clause-says, line 123 : ⟦result ≡ specs.said words (specs.view user notes.old)⟧ where user = args.user, notes = args.notes, words 
goal returns-clause-says, line 126 : ⟦result ≡ specs.said words (specs.view user notes.old)⟧ where user = args.user, notes = args.notes, words = args.words, res
goal returns-clause-keeps, line 126 : ⟦notes.new ≡ specs.added user words notes.old⟧ where user = args.user, notes = args.notes, words = args.words
```

## notes_wrong_owner

source: `0112039f986f592c`、Rattle: `2d965fc88`

```
error: `add` has goals that its tactic doesn't prove
goal returns-clause-keeps, line 126 : ⟦notes.new ≡ specs.added user words notes.old⟧ where user = args.user, notes = args.notes, words = args.words
```

## notes_wrong_place

source: `e72c46156c2ccb7d`、Rattle: `2d965fc88`

```
error: `add` has goals that its tactic doesn't prove
goal returns-clause-says, line 126 : ⟦result ≡ specs.said words (specs.view user notes.old)⟧ where user = args.user, notes = args.notes, words = args.words, res
```

## replies_head_with_body

source: `18c92678fac27a76`、Rattle: `2d965fc88`

```
error: `page` has goals that its tactic doesn't prove
goal returns, line 49 : ⟦place.new ≡ place.old ++ specs.page stays with_body start.now body.now⟧ where place = args.place, stays = args.stays, with_body = args.
```

## replies_hides_close

source: `aa0e268ac953be32`、Rattle: `2d965fc88`

```
error: `page` has goals that its tactic doesn't prove
goal returns, line 51 : ⟦place.new ≡ place.old ++ specs.page stays with_body start.now body.now⟧ where place = args.place, stays = args.stays, with_body = args.
```

## replies_no_challenge

source: `3021eb8aa40913a9`、Rattle: `2d965fc88`

```
error: `write` has goals that its tactic doesn't prove
goal returns, line 105 : ⟦place.new ≡ place.old ++ specs.written stays with_body reply.now⟧ where place = args.place, stays = args.stays, with_body = args.with_
```

## replies_no_sizes

source: `9399055efc015097`、Rattle: `2d965fc88`

```
error: `listing` has goals that its tactic doesn't prove
goal loop-words-preserved, line 28 : listing.loop-words { this-call = this-call; args = args; all = args.all; body = borrow-add-3.new; words-iterator = borrow-n
```

## replies_runs_notes

source: `4c6e75e20041840c`、Rattle: `2d965fc88`

```
error: `write` has goals that its tactic doesn't prove
goal returns, line 105 : ⟦place.new ≡ place.old ++ specs.written stays with_body reply.now⟧ where place = args.place, stays = args.stays, with_body = args.with_
```

## replies_stored

source: `a59de69045946c96`、Rattle: `2d965fc88`

```
error: `page` has goals that its tactic doesn't prove
goal returns, line 51 : ⟦place.new ≡ place.old ++ specs.page stays with_body start.now body.now⟧ where place = args.place, stays = args.stays, with_body = args.
```

## replies_wrong_length

source: `dde52c5800a5d62e`、Rattle: `2d965fc88`

```
error: `page` has goals that its tactic doesn't prove
goal returns, line 51 : ⟦place.new ≡ place.old ++ specs.page stays with_body start.now body.now⟧ where place = args.place, stays = args.stays, with_body = args.
```

## replies_wrong_place

source: `0d466b9fef901bb3`、Rattle: `2d965fc88`

```
error: `write` has goals that its tactic doesn't prove
goal returns, line 105 : ⟦place.new ≡ place.old ++ specs.written stays with_body reply.now⟧ where place = args.place, stays = args.stays, with_body = args.with_
```

## request_any_coding

source: `fc025c5aa95ca04e`、Rattle: `2d965fc88`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 467 : ⟦result ≡ specs.take_header host framing (header.name.now, header.value.now)⟧ where host = args.host, framing = args.framing, header = 
```

## request_any_expectation

source: `b07ce11bea5eabec`、Rattle: `2d965fc88`

```
error: `is_expecting` has goals that its tactic doesn't prove
goal returns, line 756 : ⟦result ≡ specs.is_expecting (header.name.now, header.value.now)⟧ where header = args.header, result = after-if-same_name.value
```

## request_any_host_value

source: `e99dc00e12eefd9a`、Rattle: `2d965fc88`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 467 : ⟦result ≡ specs.take_header host framing (header.name.now, header.value.now)⟧ where host = args.host, framing = args.framing, header = 
```

## request_any_scheme

source: `3fa6938efa3fcf0a`、Rattle: `2d965fc88`

```
error: `credential` has goals that its tactic doesn't prove
goal returns, line 980 : ⟦(elim result [ Some sent ↦ Some sent.now | None ↦ None ]) ≡ specs.credential value.now⟧ where value = args.value, result = if-is_empty
```

## request_any_unit

source: `cf0185fba186cea3`、Rattle: `2d965fc88`

```
error: `byte_range` has goals that its tactic doesn't prove
goal returns-then-len-eq0, line 874 : ⟦result ≡ specs.byte_range value.now⟧ where value = args.value, result = match-content_length.value
goal returns-then-len-eq0-2, line 883 : ⟦result ≡ specs.byte_range value.now⟧ where value = args.value, result = option-Option-make-Some (TupleOf (cons (option-
goal returns, line 888 : ⟦result ≡ specs.byte_range value.now⟧ where value = args.value, result = match-content_length-3.value
```

## request_body_of_chunks

source: `9916d1172c2dd556`、Rattle: `2d965fc88`

```
error: `counted_in` has goals that its tactic doesn't prove
goal returns, line 1004 : ⟦result ≡ specs.counted_in (specs.parse_headers headers.now)⟧ where headers = args.headers, result = match-lone.value
```

## request_body_with_next

source: `4021e0d7d62690d7`、Rattle: `2d965fc88`

```
error: `body` has goals that its tactic doesn't prove
goal returns, line 1024 : ⟦(elim result [ Some it ↦ Some it.now | None ↦ None ]) ≡ specs.body_in input.now size⟧ where input = args.input, size = args.size, res
```

## request_chunked

source: `59cb2c12347c3b98`、Rattle: `2d965fc88`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 467 : ⟦result ≡ specs.take_header host framing (header.name.now, header.value.now)⟧ where host = args.host, framing = args.framing, header = 
error: `counted_in` has goals that its tactic doesn't prove
goal returns-else-lone, line 1001 : ⟦result ≡ specs.counted_in (specs.parse_headers headers.now)⟧ where headers = args.headers, result = option-Option-make-None
goal returns, line 1007 : ⟦result ≡ specs.counted_in (specs.parse_headers headers.now)⟧ where headers = args.headers, result = match-lone-2.value
```

## request_control_bytes

source: `05f5bdb15c35119a`、Rattle: `2d965fc88`

```
error: `is_target` has goals that its tactic doesn't prove
goal loop-byte-preserved, line 201 : is_target.loop-byte { this-call = this-call; args = args; bytes = args.bytes; byte-iterator = borrow-next.new; byte-iterato
```

## request_cuts_last_letter

source: `2b625d778a6e552e`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `(known.loop-size.size - 1)` (expected), right after `take`, and the other has `known.loop-size.size
```

## request_date_beats_tag

source: `61296ce4e647881d`、Rattle: `2d965fc88`

```
error: `value_unless` has goals that its tactic doesn't prove
goal returns-else-lone, line 948 : ⟦(elim result [ Some value ↦ Some value.now | None ↦ None ]) ≡ specs.value_unless over.now name.now input.now⟧ where over = a
goal returns, line 953 : ⟦(elim result [ Some value ↦ Some value.now | None ↦ None ]) ≡ specs.value_unless over.now name.now input.now⟧ where over = args.over, 
```

## request_decimal_chunk

source: `cee4085187578081`、Rattle: `2d965fc88`

```
error: `step` has goals that its tactic doesn't prove
goal returns, line 563 : ⟦result ≡ specs.step place byte⟧ where place = args.place, byte = args.byte, result = match-place.value
```

## request_empty_method

source: `e4c29c96062dbe96`、Rattle: `2d965fc88`

```
error: `is_method` has goals that its tactic doesn't prove
goal returns, line 128 : ⟦result ≡ specs.is_method bytes.now⟧ where bytes = args.bytes, result = true
```

## request_empty_path

source: `af56f6bef17e0cd8`、Rattle: `2d965fc88`

```
error: `target_path` has goals that its tactic doesn't prove
goal returns, line 194 : ⟦result.now ≡ specs.target_path target.now⟧ where target = args.target, result = before-path.result
```

## request_empty_token

source: `3c447d17afe8a6d4`、Rattle: `2d965fc88`

```
error: `credential` has goals that its tactic doesn't prove
goal returns, line 980 : ⟦(elim result [ Some sent ↦ Some sent.now | None ↦ None ]) ≡ specs.credential value.now⟧ where value = args.value, result = option-Opti
```

## request_exact_case

source: `1b893434e939012f`、Rattle: `2d965fc88`

```
error: `needs.same_name-returns-then-lower-lower-goal`: module `Rattle.request_exact_case.crate.needs` has no `same_name-returns-then-lower-lower-goal` that can
error: record `needs.same_name-known-10` has no field `lower`
error: `same_name` has goals that its tactic doesn't prove
goal returns-then-one-other, line 312 : ⟦result ≡ specs.same_name one.now other.now⟧ where one = args.one, other = args.other, result = false
```

## request_first_of_two

source: `a183533c817db1f5`、Rattle: `2d965fc88`

```
error: `lone` has goals that its tactic doesn't prove
goal rows-preserved, line 915 : lone.rows { this-call = this-call; args = args; headers = args.headers; name = args.name; rest = in-Some-next_header.field-0.1; 
```

## request_first_row_only

source: `49fae9b8848e2d12`、Rattle: `2d965fc88`

```
error: `stays_open` has goals that its tactic doesn't prove
goal returns-then-len-len, line 747 : ⟦result ≡ specs.stays_open input.now⟧ where input = args.input, result = true
```

## request_first_tag_only

source: `f6ee413b74bf37d2`、Rattle: `2d965fc88`

```
error: expected type `◌≡◌ {?ℓ9} {A = ?5 this_target known} (?6 this_target known) (?7 this_target known)`, but this has type `known.len.result ≤ known.len-2.res
error: expected type `known.len.result ≢ known.len-2.result`, but this has type `known.len-2.result < known.len.result`
```

## request_forgets_body

source: `498e5057ac6b7517`、Rattle: `2d965fc88`

```
error: `finish` has goals that its tactic doesn't prove
goal returns, line 634 : ⟦result ≡ specs.add_to used (specs.body_size (specs.conclude host framing) body.now)⟧ where host = args.host, framing = args.framing, u
```

## request_if_match_as_none

source: `b2d0f9c0fc443678`、Rattle: `2d965fc88`

```
error: `lacks_tag` has goals that its tactic doesn't prove
goal returns, line 858 : ⟦result ≡ specs.lacks_tag input.now tag.now⟧ where input = args.input, tag = args.tag, result = match-tag_in.value
```

## request_if_match_takes_weak

source: `6238a64981ba75c4`、Rattle: `2d965fc88`

```
error: `is_this` has goals that its tactic doesn't prove
goal returns, line 786 : ⟦result ≡ specs.is_this weak tag.now item.now⟧ where weak = args.weak, tag = args.tag, item = args.item, result = eq.result
```

## request_ignores_close

source: `c036dc45250d57cb`、Rattle: `2d965fc88`

```
error: `allows_next` has goals that its tactic doesn't prove
goal returns, line 727 : ⟦result ≡ specs.allows_next (header.name.now, header.value.now)⟧ where header = args.header, result = true
```

## request_ignores_if_range

source: `8765286edeaa6dd5`、Rattle: `2d965fc88`

```
error: `asks_range` has goals that its tactic doesn't prove
goal returns-then-not-is_same_file, line 932 : ⟦result ≡ specs.asks_range input.now tag.now⟧ where input = args.input, tag = args.tag, result = option-Option-ma
goal returns, line 937 : ⟦result ≡ specs.asks_range input.now tag.now⟧ where input = args.input, tag = args.tag, result = after-match-lone.value
```

## request_keeps_front_blanks

source: `4db4f215f4ac6e62`、Rattle: `2d965fc88`

```
error: `value_unless` has goals that its tactic doesn't prove
goal returns, line 953 : ⟦(elim result [ Some value ↦ Some value.now | None ↦ None ]) ≡ specs.value_unless over.now name.now input.now⟧ where over = args.over, 
```

## request_last_expectation

source: `fdba9ba71c4ce9ce`、Rattle: `2d965fc88`

```
error: `expects` has goals that its tactic doesn't prove
goal rows-preserved, line 776 : expects.rows { this-call = this-call; args = args; input = args.input; line = in-Some.field-0; rest = in-Some-next_header-2.fiel
```

## request_last_row_only

source: `1e5960e3bd0166f9`、Rattle: `2d965fc88`

```
error: `tag_in` has goals that its tactic doesn't prove
goal rows-preserved, line 837 : tag_in.rows { this-call = this-call; args = args; name = args.name; weak = args.weak; input = args.input; tag = args.tag; line =
```

## request_length_then_chunked

source: `798e07e99150ca9d`、Rattle: `2d965fc88`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 467 : ⟦result ≡ specs.take_header host framing (header.name.now, header.value.now)⟧ where host = args.host, framing = args.framing, header = 
```

## request_line_feed_in_note

source: `e5c8e2aa4cd14c62`、Rattle: `2d965fc88`

```
error: `step` has goals that its tactic doesn't prove
goal returns, line 563 : ⟦result ≡ specs.step place byte⟧ where place = args.place, byte = args.byte, result = match-place.value
```

## request_line_feed_only

source: `3fd367cdfaa06d8a`、Rattle: `2d965fc88`

```
error: `parse_header` has goals that its tactic doesn't prove
goal returns, line 293 : ⟦elim result [ Some it ↦ specs.parse_header row.now ≡ Some (it.name.now, it.value.now) | None ↦ specs.parse_header row.now ≡ None ]⟧ wh
```

## request_long_chunk

source: `8e55c1f56f4697d8`、Rattle: `2d965fc88`

```
error: `step` has goals that its tactic doesn't prove
goal returns, line 563 : ⟦result ≡ specs.step place byte⟧ where place = args.place, byte = args.byte, result = match-place.value
```

## request_no_authority

source: `7b094a21e6bc1e0e`、Rattle: `2d965fc88`

```
error: `is_absolute` has goals that its tactic doesn't prove
goal returns, line 165 : ⟦result ≡ specs.is_absolute target.now⟧ where target = args.target, result = same_name.result
```

## request_no_host

source: `2cf579a8de39826a`、Rattle: `2d965fc88`

```
error: `finish` has goals that its tactic doesn't prove
goal returns, line 631 : ⟦result ≡ specs.add_to used (specs.body_size (specs.conclude host framing) body.now)⟧ where host = args.host, framing = args.framing, u
```

## request_no_return_after_chunk

source: `8a06e38f2ae47fe8`、Rattle: `2d965fc88`

```
error: `step` has goals that its tactic doesn't prove
goal returns, line 563 : ⟦result ≡ specs.step place byte⟧ where place = args.place, byte = args.byte, result = match-place.value
```

## request_no_version

source: `943e90224f421638`、Rattle: `2d965fc88`

```
error: `parse_line` has goals that its tactic doesn't prove
goal returns, line 226 : ⟦elim result [ Some it ↦ specs.parse_line input.now ≡ Some (it.method.now, it.target.now, it.rest.now) | None ↦ specs.parse_line input.
```

## request_out_of_bounds

source: `1c9d85fd58d50a64`、Rattle: `2d965fc88`

```
error: `is_target` has goals that its tactic doesn't prove
goal in_bounds-bytes, line 206 : 0 < (length args.bytes.now)
```

## request_overflow

source: `6bc1dfc73d882b9c`、Rattle: `2d965fc88`

```
error: `needs.content_length-returns-then-number-gt1000000000000000-goal`: module `Rattle.request_overflow.crate.needs` has no `content_length-returns-then-numb
error: `content_length` has goals that its tactic doesn't prove
goal loop-digit-preserved, line 424 : content_length.loop-digit { this-call = this-call; args = args; value = args.value; digits = word-digits.result; number = 
```

## request_query_space

source: `4aa872ddff795d8f`、Rattle: `2d965fc88`

```
error: `is_target` has goals that its tactic doesn't prove
goal loop-byte-preserved, line 201 : is_target.loop-byte { this-call = this-call; args = args; bytes = args.bytes; byte-iterator = borrow-next.new; byte-iterato
```

## request_refuses_dash

source: `1c3b2e08cd338568`、Rattle: `2d965fc88`

```
error: `is_method` has goals that its tactic doesn't prove
goal returns-else-byte, line 125 : ⟦result ≡ specs.is_method bytes.now⟧ where bytes = args.bytes, result = false
```

## request_refuses_weak

source: `050ef4739dfeb271`、Rattle: `2d965fc88`

```
error: `is_this` has goals that its tactic doesn't prove
goal returns, line 786 : ⟦result ≡ specs.is_this weak tag.now item.now⟧ where weak = args.weak, tag = args.tag, item = args.item, result = eq.result
```

## request_reversed_range

source: `88dfd6b4fcc01181`、Rattle: `2d965fc88`

```
error: `byte_range` has goals that its tactic doesn't prove
goal returns, line 888 : ⟦result ≡ specs.byte_range value.now⟧ where value = args.value, result = match-content_length-3.value
```

## request_skips_bad_row

source: `19dcd3d36af61157`、Rattle: `2d965fc88`

```
error: record `needs.read_headers-known-16` has no field `in-Some` (did you mean `in-None`?)
error: `read_headers` has goals that its tactic doesn't prove
goal rows-preserved-2, line 665 : read_headers.rows { this-call = this-call; args = args; input = args.input; start = args.start; rest = after-rest-2.result; us
goal rows-smaller-2, line 665 : (read_headers.rows-measure { args = { input = args.input.now; start = args.start; }; input = args.input.now; rest = after-rest-2
```

## request_space_in_name

source: `1eb8a9ea3aab3b11`、Rattle: `2d965fc88`

```
error: `is_name_byte` has goals that its tactic doesn't prove
goal returns, line 245 : ⟦result ≡ specs.is_name_byte byte⟧ where byte = args.byte, result = after-if-byte.value
```

## request_star_among_tags

source: `f5a5df563049dbd3`、Rattle: `2d965fc88`

```
error: `is_this` has goals that its tactic doesn't prove
goal returns, line 786 : ⟦result ≡ specs.is_this weak tag.now item.now⟧ where weak = args.weak, tag = args.tag, item = args.item, result = after-if-eq.value
```

## request_stops_at_zero

source: `d9afa3a4af4159bf`、Rattle: `2d965fc88`

```
error: `step` has goals that its tactic doesn't prove
goal returns, line 563 : ⟦result ≡ specs.step place byte⟧ where place = args.place, byte = args.byte, result = match-place.value
```

## request_swapped

source: `efdbe1954358d8e9`、Rattle: `2d965fc88`

```
error: list a lemma about the terms that it did not look into, or the instance that you need, `grind (h a)` — `grind` found no proof.
error: `parse` has goals that its tactic doesn't prove
goal returns-clause-computed, line 693 : ⟦elim result [ Some it ↦ specs.parse input.now ≡ Some (it.method.now, it.target.now, it.size) | None ↦ specs.parse inpu
```

## request_tag_by_prefix

source: `c61435f42453a420`、Rattle: `2d965fc88`

```
error: `is_this` has goals that its tactic doesn't prove
goal returns, line 786 : ⟦result ≡ specs.is_this weak tag.now item.now⟧ where weak = args.weak, tag = args.tag, item = args.item, result = starts_with-2.result
```

## request_token_and_more

source: `f2124fb43ab1ea2e`、Rattle: `2d965fc88`

```
error: `credential` has goals that its tactic doesn't prove
goal returns, line 980 : ⟦(elim result [ Some sent ↦ Some sent.now | None ↦ None ]) ≡ specs.credential value.now⟧ where value = args.value, result = if-is_empty
```

## request_too_early

source: `7f49eb0fb93c685e`、Rattle: `2d965fc88`

```
error: `least` has goals that its tactic doesn't prove
goal returns, line 594 : ⟦result ≡ specs.least place⟧ where place = args.place, result = match-place.value
```

## request_two_hosts

source: `e9106e239ec5a382`、Rattle: `2d965fc88`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 467 : ⟦result ≡ specs.take_header host framing (header.name.now, header.value.now)⟧ where host = args.host, framing = args.framing, header = 
```

## request_two_lengths

source: `0616908671e94df4`、Rattle: `2d965fc88`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 467 : ⟦result ≡ specs.take_header host framing (header.name.now, header.value.now)⟧ where host = args.host, framing = args.framing, header = 
```

## request_unbounded_chunk

source: `29cf53db1f36e0fd`、Rattle: `2d965fc88`

```
error: `grown` has goals that its tactic doesn't prove
goal returns, line 490 : ⟦result ≡ specs.grown size⟧ where size = args.size, result = option-Option-make-Some Place-Value (Place-make-Sizing args.size)
```

## request_unfinished

source: `ff28540375eb0a1e`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two types differ only where one has `known.finish.result` (expected) and the other has `none` (found)
error: record `needs.read_headers-known-11` has no field `finish`
error: record `needs.read_headers-known-3` has no field `len-3` (did you mean `len-2`?) (an operator that touches a label is read as a part of it)
error: `read_headers` has goals that its tactic doesn't prove
goal finish-then-row-eq13-requires, line 652 : ⟦(used + length body.now < 2 ^ 63 + 2) × ((n : ℕ) → framing ≡ Some (specs.Counted n) → n ≤ specs.largest)⟧ where 
```

## request_zero_in_value

source: `5867ca3d78406962`、Rattle: `2d965fc88`

```
error: `is_value_byte` has goals that its tactic doesn't prove
goal returns, line 262 : ⟦result ≡ specs.is_value_byte byte⟧ where byte = args.byte, result = after-if-byte-eq9.value
```

## web_file_accepts_when_stopping

source: `e17ced907a8d697d`、Rattle: `2d965fc88`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## web_file_always_unmodified

source: `ea00a2887b22219a`、Rattle: `2d965fc88`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-has_it-clause-right, line 357 : ⟦specs.IsRight today request.now (specs.found_as result tag.new changed.new)⟧ where today = args.today, reques
```

## web_file_blames_itself

source: `624281733fb87625`、Rattle: `2d965fc88`

```
error: expected type `◌≡◌ {A = ℕ} 1 0`, but this has type `◌≡◌ {A = ℕ} 1 1`
```

## web_file_drops_date

source: `26219e393db8f5da`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `(option-Option-make-None {𝓁} ℕ)` (expected), right after `stamped`, and the other has `known.read_t
```

## web_file_follows_symlinks

source: `4f8b89cafc269c89`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two types differ only where one has `526592` (expected) and the other has `657664` (found)
error: as printed, the two types differ only where one has `657664` (expected), right after `IsOpenWith`, and the other has `526592` (found)
error: as printed, the two types first differ where one has `657664` (expected), right after `IsOpenWith`, and the other has `526592` (found)
```

## web_file_forgets_listener

source: `66a55731653197d9`、Rattle: `2d965fc88`

```
error: `record {if-is_full-2 : record {is : Equal {𝓁} Bool known.loop-number.is_full true}; if-pending-then-is_full : record {is : Equal {𝓁} Bool known.loop-num
error: `needs.main-epoll_ctl_mod-requires-goal`: module `Rattle.web_file_forgets_listener.crate.needs` has no `main-epoll_ctl_mod-requires-goal` that can be nam
error: `needs.main-epoll_ctl_mod-always-goal`: module `Rattle.web_file_forgets_listener.crate.needs` has no `main-epoll_ctl_mod-always-goal` that can be named f
error: `main` has goals that its tactic doesn't prove
goal epoll_ctl_del-always, line 766 : AtEveryEvent (λ now. os-linux-epoll_ctl_del-io-always-as-written { } loop-number.io now this-call in-Some.field-0.1 2 desc
```

## web_file_forgets_running

source: `f480dee624903ca5`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two types differ only where one has `(Some way.borrow-as_mut.new)` (expected) and the other has `None` (found)
```

## web_file_forgets_sigterm

source: `43c6f49e27e4d009`、Rattle: `2d965fc88`

```
error: expected type `AtEveryEvent {𝓁, 0, 0} (λ now. os-linux-signalfd4-io-always-as-written {𝓁} record {} before.before.epoll_ctl_add.io now ((((before.before.
```

## web_file_forgets_to_count

source: `e07a778e60710bd4`、Rattle: `2d965fc88`

```
error: `record {connection : net-logged-Connection-Value; log : io-session-StdoutSession-Value; input : ListOf ℕ; whole : boxed-Box-Value (ListOf ℕ) alloc-Globa
```

## web_file_forgets_unwatched

source: `24f6cedf3b02bb6b`、Rattle: `2d965fc88`

```
error: `record {in-Ok : record {field-0 : net-logged-Connection-Value; is : Equal {𝓁} (result-Result-Value net-logged-Connection-Value io-Errno-Value) way.accep
```

## web_file_from_the_future

source: `7d6cbd25a8bfdefa`、Rattle: `2d965fc88`

```
error: `told` has goals that its tactic doesn't prove
goal returns, line 212 : ⟦result ≡ specs.told today changed⟧ where today = args.today, changed = args.changed, result = option-Option-make-Some ℕ in-Some-2.fiel
goal returns-clause-writable, line 212 : ⟦specs.IsWritable result⟧ where result = option-Option-make-Some ℕ in-Some-2.field-0
```

## web_file_guesses_date

source: `7a506e6cdcec7144`、Rattle: `2d965fc88`

```
error: `read_today` has goals that its tactic doesn't prove
goal returns-clause-tells, line 193 : ⟦specs.Tells connection.old.file connection.new.file result⟧ where connection = args.connection, result = if-seconds-lt253
```

## web_file_holds_older

source: `a14a53eef0a6935f`、Rattle: `2d965fc88`

```
error: `has_it` has goals that its tactic doesn't prove
goal returns, line 262 : ⟦result ≡ specs.has_it today request.now tag.now changed⟧ where today = args.today, request = args.request, tag = args.tag, changed = a
```

## web_file_ignores_stop

source: `3a5376ac773e52d8`、Rattle: `2d965fc88`

```
error: expected type `false || true ≡ ?1 this_target the-converse-future known way`, but this has type `false ≡ known.after-if-called.stopping`
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## web_file_leaves_open

source: `21d26383c109b6e3`、Rattle: `2d965fc88`

```
error: as printed, the two types differ only where one has `known.loop-number.number` (expected), right after `get_elem? known.after-if-has_news.slots`, and the
```

## web_file_leaves_unasked

source: `ab1b0d0ba6aecd82`、Rattle: `2d965fc88`

```
error: `inl` is not a constructor of `Phase`, the data type that the expected type `IsAt true (phase known.prepare-listener.io)` ends in: it is a constructor of
```

## web_file_logs_cut

source: `f3389c7f25205a0e`、Rattle: `2d965fc88`

```
error: expected type `known.await-send.result ≡ true`, but this has type `Equal {𝓁} Bool known.await-send.result false`
error: record `needs.converse-known-86` has no field `borrow-journal` (did you mean `borrow-journal-2`?)
error: `converse` has goals that its tactic doesn't prove
goal journal-2-requires, line 634 : ⟦specs.MayDo StdoutSession-ghosts.allows log.old (specs.IsWrite 1 (specs.line request.now response.now))⟧ where log = { old 
```

## web_file_logs_nothing

source: `55fec268991f9a52`、Rattle: `2d965fc88`

```
error: `journal` has goals that its tactic doesn't prove
goal returns, line 496 : ⟦specs.Logs log.old (specs.line request.now response.now) log.new⟧ where log = args.log, request = args.request, response = args.respon
```

## web_file_logs_other

source: `b2cf1db36de28d85`、Rattle: `2d965fc88`

```
error: computed as far as they go, the two types differ only where one has `known.after-match-note_page.response` (expected) and the other has `known.split_at-r
```

## web_file_logs_too_little

source: `2cd49c654d593ad6`、Rattle: `2d965fc88`

```
error: `journal` has goals that its tactic doesn't prove
goal write-requires-clause-allowed, line 494 : ⟦specs.fs.MayDo StdoutSession-ghosts.allows self.old (specs.fs.IsWrite 1 bytes.now)⟧ where self = args.log, bytes
goal returns, line 494 : ⟦specs.Logs log.old (specs.line request.now response.now) log.new⟧ where log = args.log, request = args.request, response = args.respon
```

## web_file_logs_twice

source: `76cddc79db89c9ca`、Rattle: `2d965fc88`

```
error: as printed, the two types differ only where one has `known.borrow-journal-2.new` (expected), right after `Beside known.borrow-send.new.file`, and the oth
error: `converse` has goals that its tactic doesn't prove
goal journal-2-requires, line 634 : ⟦specs.MayDo StdoutSession-ghosts.allows log.old (specs.IsWrite 1 (specs.line request.now response.now))⟧ where log = { old 
```

## web_file_mistakes_arrival

source: `dc9cd18a4aca351e`、Rattle: `2d965fc88`

```
error: `record {if-number-eq33 : record {is : Equal {𝓁} (Natural {𝓁}) way.number.result 33}; arrived-is : Equal {𝓁} Bool arm.if-number-eq33.arrived known.loop-i
```

## web_file_never_ends

source: `01695685c57db5e7`、Rattle: `2d965fc88`

```
error: `may_stay` has goals that its tactic doesn't prove
goal returns, line 484 : ⟦specs.MayStay result late request.now served⟧ where request = args.request, late = args.late, served = args.served, result = after-if-
```

## web_file_notes_as_first

source: `20760d611857e0a6`、Rattle: `2d965fc88`

```
error: `answer_note` has goals that its tactic doesn't prove
goal invariant_of, line 577 : Table-invariant-as-written { notes = borrow-respond.new; of = clone-2.result; }
goal returns, line 580 : ⟦specs.AnswersNote (specs.run_of book.now.of.1.file) request.now stays result⟧ where book = args.book, request = args.request, stays = 
```

## web_file_notes_drop_date

source: `8a3cf71bb840e0cb`、Rattle: `2d965fc88`

```
error: `converse` has goals that its tactic doesn't prove
goal send-requires-clause-answers, line 630 : ⟦specs.Answers stays connection.old.file response.now⟧ where connection = { old = borrow-read_today.new; new = bor
```

## web_file_notes_from_file

source: `01631383ecb409ac`、Rattle: `2d965fc88`

```
error: `converse` has goals that its tactic doesn't prove
goal send-requires-clause-answers, line 633 : ⟦specs.Answers stays connection.old.file response.now⟧ where connection = { old = borrow-read_today.new; new = bor
```

## web_file_notes_planted

source: `2446d723820580d0`、Rattle: `2d965fc88`

```
error: `answer_note` has goals that its tactic doesn't prove
goal invariant_of, line 578 : Table-invariant-as-written { notes = borrow-respond.new; of = clone-2.result; }
goal returns, line 581 : ⟦specs.AnswersNote (specs.run_of book.now.of.1.file) request.now stays result⟧ where book = args.book, request = args.request, stays = 
```

## web_file_notes_reads_leftover

source: `2e44f37fcd1bfdf1`、Rattle: `2d965fc88`

```
error: `converse` has goals that its tactic doesn't prove
goal answer_note-note_page-requires, line 605 : ⟦specs.HeardFromNowOn (specs.run_of book.now.of.1.file) request.now⟧ where book = args.book, request = { now = b
goal send-requires-clause-answers, line 630 : ⟦specs.Answers stays connection.old.file response.now⟧ where connection = { old = borrow-read_today.new; new = bor
```

## web_file_notes_say_stay

source: `fde9d869a4d04801`、Rattle: `2d965fc88`

```
error: `answer_note` has goals that its tactic doesn't prove
goal returns, line 580 : ⟦specs.AnswersNote (specs.run_of book.now.of.1.file) request.now stays result⟧ where book = args.book, request = args.request, stays = 
```

## web_file_opens_unasked

source: `9f365af1704b7a9b`、Rattle: `2d965fc88`

```
error: as printed, the two types differ only where one has `104 ∷ 101 ∷ 108 ∷ 108 ∷ 111 ∷ 46 ∷ 104 ∷ 116 ∷ 109 ∷ 108 ∷ [], known.in-Some-wanted.field-0.1`
error: as printed, the two types first differ where one has `way.in-Some-wanted.field-0.0.now` (expected), right after `… ) known.in-Some.is known.next.ensures.
```

## web_file_other_change

source: `631a9aad0b3bca59`、Rattle: `2d965fc88`

```
error: as printed, the two types differ only where one has `known.cast_unsigned-seconds.result` (expected), right after `known.written_at-changed.result ≡ writt
```

## web_file_outside_as_whole

source: `97bf08d528c34789`、Rattle: `2d965fc88`

```
error: `answer_file` has goals that its tactic doesn't prove
goal returns, line 411 : ⟦(changed : Option ℕ) → take result page.new ≡ specs.file_answer stays request.now name.now with_body (specs.found_as found tag.now cha
```

## web_file_refuses_same

source: `8233863956bdadc0`、Rattle: `2d965fc88`

```
error: `refuses` has goals that its tactic doesn't prove
goal returns, line 248 : ⟦result ≡ specs.refuses today request.now tag.now changed⟧ where today = args.today, request = args.request, tag = args.tag, changed = 
```

## web_file_sends_from_start

source: `44da18d308de1915`、Rattle: `2d965fc88`

```
error: as printed, the two types first differ where one has `0` (expected), right after `length (drop`, and the other has `known.loop-start.start` (found)
error: as printed, the two types differ only where one has `drop 0 known.args.response.now ≡ ?2 this_target generics known` (expected), right after `take known.
error: computed as far as they go, the two values differ only where one has `known.args.response.now` (found) and the other has `(drop known.loop-start.start kn
```

## web_file_stays_after_cut

source: `87728a06361b1d9b`、Rattle: `2d965fc88`

```
error: `send` has goals that its tactic doesn't prove
goal returns-else-is_late, line 429 : (send-clauses generics.File-ghosts args.connection args.response args.stays).ensures true
```
