# 壊した版の検査結果

check.sh が書き出す（手で直さない）。

## answers_any_method

source: `d79cd026e7ad86b8`、Rattle: `c3ee4e107`

```
error: `for_get` has goals that its tactic doesn't prove
goal returns, line 63 : ⟦result.now ≡ specs.for_get stays method.now page.now⟧ where stays = args.stays, method = args.method, page = args.page, result = if-len
```

## answers_any_name

source: `ebe2833180d33cf9`、Rattle: `c3ee4e107`

```
error: `named` has goals that its tactic doesn't prove
goal returns, line 177 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.named path.now with_body⟧ where path = args.path, with_body = ar
```

## answers_cuts_at_percent

source: `938ed3ff008fe51f`、Rattle: `c3ee4e107`

```
error: record `needs.decoded-known-20` has no field `split_at` (did you mean `split_at-2`?)
error: `decoded` has goals that its tactic doesn't prove
goal returns-else-unescape, line 139 : ⟦result.now ≡ specs.decoded path.now⟧ where path = args.path, result = split_at.result.0
```

## answers_cuts_large_file

source: `f6ed628294fb33a8`、Rattle: `c3ee4e107`

```
error: `file_response` has goals that its tactic doesn't prove
goal returns, line 233 : ⟦result.now ≡ specs.file_response stays input.now name.now with_body (specs.found_in found contents.now)⟧ where stays = args.stays, inp
```

## answers_early

source: `4aa34352e668c189`、Rattle: `c3ee4e107`

```
error: `has_end` has goals that its tactic doesn't prove
goal returns-then-starts_with, line 25 : ⟦result ≡ specs.has_end input.now⟧ where input = args.input, result = true
```

## answers_eats_two

source: `bd656f91a94f437f`、Rattle: `c3ee4e107`

```
error: as printed, the two types differ only where one has `2` (expected), right after `decode known.loop-rest.rest.now ≡ put way.in-Some.field-0 (decode (drop`
```

## answers_file_for_post

source: `2b28d92c0f6f2597`、Rattle: `c3ee4e107`

```
error: `wanted` has goals that its tactic doesn't prove
goal returns, line 200 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.wanted input.now⟧ where input = args.input, result = after-if-si
```

## answers_file_head_body

source: `c595e9f1a6c3983e`、Rattle: `c3ee4e107`

```
error: `wanted` has goals that its tactic doesn't prove
goal returns, line 200 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.wanted input.now⟧ where input = args.input, result = after-if-si
```

## answers_forgets_high

source: `3a1c24d7358579db`、Rattle: `c3ee4e107`

```
error: `unescape` has goals that its tactic doesn't prove
goal returns, line 124 : ⟦specs.Unescapes rest.now result⟧ where rest = args.rest, result = option-Option-make-Some ℕ (in-Some.field-0 + in-Some-digit.field-0)
```

## answers_forgets_to_say

source: `bde37c855f57f8db`、Rattle: `c3ee4e107`

```
error: `route` has goals that its tactic doesn't prove
goal returns, line 78 : ⟦result.now ≡ specs.route stays method.now path.now⟧ where stays = args.stays, method = args.method, path = args.path, result = if-same.
```

## answers_head_cut_short

source: `b3a91efdf3a34ff1`、Rattle: `c3ee4e107`

```
error: as printed, the two types differ only where one has `2` (expected), right after `take (known.loop-count.count +`, and the other has `4` (found)
```

## answers_head_with_body

source: `92c1b134a70b8667`、Rattle: `c3ee4e107`

```
error: `reply` has goals that its tactic doesn't prove
goal returns, line 92 : ⟦result.now ≡ specs.reply stays size method.now path.now⟧ where stays = args.stays, size = args.size, method = args.method, path = args.
```

## answers_hides_health

source: `e0711afabe6a3643`、Rattle: `c3ee4e107`

```
error: `wanted` has goals that its tactic doesn't prove
goal returns, line 200 : ⟦elim result [ Some it ↦ Some (it.0.now, it.1) | None ↦ None ] ≡ specs.wanted input.now⟧ where input = args.input, result = if-size-gt4
```

## answers_ignores_body

source: `91c0fe024d1bcb07`、Rattle: `c3ee4e107`

```
error: `is_ready` has goals that its tactic doesn't prove
goal returns, line 246 : ⟦result ≡ specs.is_ready input.now⟧ where input = args.input, result = true
```

## answers_keeps_query

source: `9a9560e26c88fd51`、Rattle: `c3ee4e107`

```
error: `respond` has goals that its tactic doesn't prove
goal returns, line 166 : ⟦result.now ≡ specs.respond stays input.now⟧ where stays = args.stays, input = args.input, result = match-parse.value-2
```

## answers_no_limit

source: `e2c3b8f93922ff8b`、Rattle: `c3ee4e107`

```
error: `full_reply` has goals that its tactic doesn't prove
goal returns, line 85 : ⟦result.now ≡ specs.full_reply stays size method.now path.now⟧ where stays = args.stays, size = args.size, method = args.method, path = 
```

## answers_raw_path

source: `5fc771a1cc0a8d7c`、Rattle: `c3ee4e107`

```
error: `respond` has goals that its tactic doesn't prove
goal returns, line 166 : ⟦result.now ≡ specs.respond stays input.now⟧ where stays = args.stays, input = args.input, result = match-parse.value-2
```

## answers_stays_anyway

source: `e8abda881d76fdd3`、Rattle: `c3ee4e107`

```
error: `persists` has goals that its tactic doesn't prove
goal returns, line 259 : ⟦result ≡ specs.persists input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_stays_with_rest

source: `659b48c6bcbb20f6`、Rattle: `c3ee4e107`

```
error: `persists` has goals that its tactic doesn't prove
goal returns, line 259 : ⟦result ≡ specs.persists input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_waits_for_large

source: `9e6e7b14cd6e1da6`、Rattle: `c3ee4e107`

```
error: `is_ready` has goals that its tactic doesn't prove
goal returns, line 246 : ⟦result ≡ specs.is_ready input.now⟧ where input = args.input, result = match-parse.value-2
```

## answers_whole_buffer

source: `bb24da7acf0822cf`、Rattle: `c3ee4e107`

```
error: `file_response` has goals that its tactic doesn't prove
goal returns, line 233 : ⟦result.now ≡ specs.file_response stays input.now name.now with_body (specs.found_in found contents.now)⟧ where stays = args.stays, inp
```

## answers_wrong_hex

source: `a137bd8a72a9c29c`、Rattle: `c3ee4e107`

```
error: `digit` has goals that its tactic doesn't prove
goal returns, line 108 : ⟦result ≡ specs.digit byte⟧ where byte = args.byte, result = after-if-byte.value
goal returns-clause-small, line 108 : ⟦(it : ℕ) → result ≡ Some it → it < 16⟧ where result = after-if-byte.value
```

## clock_long_time_limit

source: `6f544fc49a84910a`、Rattle: `c3ee4e107`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns, line 36 : ⟦result ≡ specs.is_late started now⟧ where started = args.started, now = args.now, result = after-if-now-started.value
```

## clock_trusts_broken_clock

source: `731a38174390f479`、Rattle: `c3ee4e107`

```
error: `is_late` has goals that its tactic doesn't prove
goal returns-else-now, line 34 : ⟦result ≡ specs.is_late started now⟧ where started = args.started, now = args.now, result = false
```

## clock_wall_clock

source: `7147a8a122f5bb9a`、Rattle: `c3ee4e107`

```
error: `seconds` has goals that its tactic doesn't prove
goal clock_gettime-answer-always, line 18 : AtEveryEvent (λ now. os-linux-clock_gettime-io-always-as-written { } io.old now this-call 0 { old = replicate 16 0; 
goal returns-then-answer-ne0, line 20 : seconds-io-ensures-as-written { } io.old clock_gettime-answer.io (at_return this-call) (option-Option-make-None ℕ)
goal returns, line 23 : seconds-io-ensures-as-written { } io.old clock_gettime-answer.io (at_return this-call) (option-Option-make-Some ℕ from_le_bytes.result)
```

## connection_answers_unasked

source: `238f09c2e90dbb49`、Rattle: `c3ee4e107`

```
error: expected type `known.args.self.old.served ≤ 0`, but this has type `known.args.self.old.count ≤ 0` — `omega` may prove what is wanted; `omega h` also read
error: expected type `0 < known.args.self.old.served`, but this has type `0 < known.args.self.old.count` — `omega` may prove what is wanted; `omega h` also read
```

## connection_closes_when_blocked

source: `02b3403d647446ef`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ, and at least one is too long to quote (over 4096 bytes)
error: this λ is checked against `Unit {0}`, which is not a function or extension (path) type
```

## connection_endless_requests

source: `4f372f6603809ef4`、Rattle: `c3ee4e107`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## connection_forgets_served

source: `306f4c6a26699132`、Rattle: `c3ee4e107`

```
error: `needs.impl-Connection-drive-overflow_add-served-goal`: module `Rattle.connection_forgets_served.crate.needs` has no `impl-Connection-drive-overflow_add-
error: as printed, the two types first differ where one has `(known.if-sending.self.served + 1)` (expected), right after `Round`, and the other has `known.if-se
error: as printed, the two types agree until one ends (found), and the other goes on with `+ 1` (expected)
```

## connection_keeps_not_trying

source: `b446361df2ceefd5`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ only where one has `known.args.ready` (expected) and the other has `true` (found), in 2 places
```

## connection_keeps_old_clock

source: `37a3d02ab02cca73`、Rattle: `c3ee4e107`

```
error: `impl-Connection-reply` has goals that its tactic doesn't prove
goal returns, line 129 : impl-Connection-reply-io-ensures-as-written { } io.old io.old (at_return this-call) args.self args.size args.stays { }
```

## connection_keeps_old_count

source: `25c317051e4d3c23`、Rattle: `c3ee4e107`

```
error: `omega`: the goal does not follow from what it read. All of that holds, and the goal fails, at `known.args.self.old.count` = 4096. It read 8 hypotheses a
error: as printed, the two types differ only where one has `(take known.args.self.old.count known.args.self.old.input)` (expected), right after `Transfers known
error: as printed, the two types differ only where one has `false` (expected), right after `is_ready (take known.args.self.old.count known.args.self.old.input) 
```

## connection_logs_error_as_whole

source: `40bc8e8aeab77670`、Rattle: `c3ee4e107`

```
error: as printed, the two types differ only where one has `known.note-then-is_late.io` (expected), right after `known.io.old ++ known.seconds-now.ensures.io.0 
error: `impl-Connection-send` has goals that its tactic doesn't prove
goal note-then-is_late-always, line 194 : AtEveryEvent (λ now. impl-Connection-note-io-always-as-written { } seconds-now.io now this-call { now = args.self.old;
```

## connection_logs_nothing_asked

source: `3c233f79e35727ee`、Rattle: `c3ee4e107`

```
error: `impl-Connection-reply` has goals that its tactic doesn't prove
goal returns, line 130 : impl-Connection-reply-io-ensures-as-written { } io.old seconds-started.io (at_return this-call) args.self args.size args.stays { }
```

## connection_logs_to_client

source: `12a5d443307a53f9`、Rattle: `c3ee4e107`

```
error: `impl-Connection-note` has goals that its tactic doesn't prove
goal write-always, line 177 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call args.self.now.descriptor split_at.result.0) (λ now. im
goal returns, line 177 : impl-Connection-note-io-ensures-as-written { } io.old write.io (at_return this-call) args.self { }
```

## connection_logs_too_little

source: `7b64761e41a1a912`、Rattle: `c3ee4e107`

```
error: `impl-Connection-note` has goals that its tactic doesn't prove
goal write-always, line 177 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call 1 split_at.result.0) (λ now. impl-Connection-note-io-a
goal returns, line 177 : impl-Connection-note-io-ensures-as-written { } io.old write.io (at_return this-call) args.self { }
```

## connection_logs_twice

source: `f05f9f5835e05075`、Rattle: `c3ee4e107`

```
error: as printed, the two types differ only where one has `known.note-then-count-size.io` (expected), right after `known.io.old ++ known.note.ensures.io.0 ∷ []
error: `impl-Connection-send` has goals that its tactic doesn't prove
goal note-then-count-size-always, line 190 : AtEveryEvent (λ now. impl-Connection-note-io-always-as-written { } note.io now this-call { now = args.self.old; }) 
```

## connection_never_yields

source: `6a63b90fecb892db`、Rattle: `c3ee4e107`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## connection_no_time_limit

source: `db6e154f24c823db`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.args.self.old.started`, and the ot
```

## connection_reports_wait_as_over

source: `41eb127654af805b`、Rattle: `c3ee4e107`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
error: expected type `Driven known.args.ready known.args.self.old known.args.self.new known.after-if-crowded.value (transport {A = After (Moves known.args.ready
```

## connection_send_gives_up

source: `f290388fa5fead7f`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ, and at least one is too long to quote (over 4096 bytes)
```

## connection_send_no_time_limit

source: `507030f6607a83e2`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.args.self.old.started`, and the ot
```

## connection_sends_from_start

source: `96ff81dbebbfca70`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `0` (expected), right after `drop`, and the other has `known.args.self.old.count` (found)
```

## connection_sends_whole_page

source: `ff033e8dd5606e9f`、Rattle: `c3ee4e107`

```
error: `impl-Connection-reply` has goals that its tactic doesn't prove
goal returns, line 130 : impl-Connection-reply-io-ensures-as-written { } io.old seconds-started.io (at_return this-call) args.self args.size args.stays { }
```

## connection_stays_anyway

source: `b40787580ecb778a`、Rattle: `c3ee4e107`

```
error: expected type `persists known.split_at-input.result.0.now ≡ ?1 this_target known way`, but this has type `true ≡ true`
error: expected type `persists known.split_at-input.result.0.now ≡ ?1 this_target known arm way`, but this has type `true ≡ true`
```

## connection_swaps_done

source: `88a6e8e24641e4fe`、Rattle: `c3ee4e107`

```
error: this tuple has 3 components but its type has 2 (if a component of the type is itself a product, it is written as a tuple inside the tuple: `(a , (b , c))
error: expected type `Unit {0}`, but this has type `known.args.self.old.served < 99` — one side (expected) is shown computed, as a hole's goal is
```

## connection_waits_after_end

source: `8dfe74d18233166e`、Rattle: `c3ee4e107`

```
error: a tuple is checked against `Pausing known.args.self.new (calls ++ known.seconds-now.ensures.io.0 ∷ known.read.ensures.io.0.call ∷ [])`, which is not a `×
error: expected type `Tried known.args.ready known.args.self.old.served known.args.self.old.descriptor (Step-make-Wait {𝓁}) (known.seconds-now.ensures.io.0 ∷ kn
```

## connection_waits_after_error

source: `c0f0d23567b09f69`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ, and at least one is too long to quote (over 4096 bytes)
error: this λ is checked against `Unit {0}`, which is not a function or extension (path) type
```

## connection_waits_before_writing

source: `a65d6bcdf9bccd46`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `Pausing` (expected), at the start, and the other has `Holds` (found)
error: expected type `Tried known.args.ready known.args.self.old.served known.args.self.old.descriptor (Step-make-Wait {𝓁}) (known.seconds-now.ensures.io.0 ∷ kn
```

## connection_yields_busy

source: `abad9280289dbd7b`、Rattle: `c3ee4e107`

```
error: `impl-Connection-is_idle` has goals that its tactic doesn't prove
goal returns, line 213 : ⟦result ≡ specs.is_idle self.now⟧ where self = args.self, result = after-if-count-eq0.value
```

## early_reply

source: `2605e4b0e5927325`、Rattle: `c3ee4e107`

```
error: module `Rattle.early_reply.crate.needs` has no `receive-returns-then-has_end-goal` that can be named from here (names in it that begin alike: `receive-re
error: `receive` has goals that its tactic doesn't prove
goal returns-then-count-gt0, line 47 : receive-io-ensures-as-written { } io.old read.io (at_return this-call) args.buffer (option-Option-make-Some ℕ count.resul
```

## epoll_forgets_sigterm

source: `4e5bd4e75a38131c`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ only where one has `64` (expected) and the other has `0` (found)
```

## epoll_ignores_registration

source: `1d030d5ea846c10e`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `(io_after {𝓁} known.accept4_no_address-answer.io known.epoll_ctl_add.io).new`
error: `welcome` has goals that its tactic doesn't prove
goal start-else-epoll_ctl_add-eq0-always, line 175 : AtEveryEvent (λ now. impl-Connection-start-io-always-as-written { } epoll_ctl_add.io now this-call { old = 
```

## epoll_leaks_fd

source: `d477dde615371086`、Rattle: `c3ee4e107`

```
error: `turn` has goals that its tactic doesn't prove
goal returns, line 153 : turn-io-ensures-as-written { } io.old drive.io (at_return this-call) args.slot args.ready args.crowded { }
```

## epoll_misreads_check

source: `69383b58045e93d2`、Rattle: `c3ee4e107`

```
error: `is_queued` has goals that its tactic doesn't prove
goal returns, line 187 : is_queued-io-ensures-as-written { } io.old poll.io (at_return this-call) args.listener (integer_eq poll.result (pos 0))
```

## epoll_misses_first_slot

source: `b799341a9fe6fb79`、Rattle: `c3ee4e107`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
```

## epoll_never_yields

source: `55f5e6bfa4eecfd0`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ only where one has `false` (expected) and the other has `known.loop-stopping.pending` (found)
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
```

## epoll_sleeps_with_free_slot

source: `0e2ea5ecc22e91f6`、Rattle: `c3ee4e107`

```
error: expected type `known.if-again.time ≡ 0`, but this has type `Equal {𝓁} ℕ known.if-again.time 1000`
```

## epoll_stops_uncalled

source: `211ab66942cac65a`、Rattle: `c3ee4e107`

```
error: `read_news` has goals that its tactic doesn't prove
goal returns, line 138 : ⟦specs.Sorts events.now count result.ready result.arrived result.called 34⟧ where events = args.events, count = args.count, result = { 
```

## epoll_wrong_event_offset

source: `14e34359ae800638`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `12` (expected), right after `get_elem? known.args.events.now (known.loop-index.index *`, and the ot
```

## false_success

source: `03592817c0dcefcf`、Rattle: `c3ee4e107`

```
error: `record {in-Ok : record {field-0 : ⊤; is : Equal {𝓁} (result-Result-Value ⊤ io-error-Error-Value) known.write_all.result (result-Result-make-Ok {𝓁} ⊤ io-
```

## files_blocks

source: `a45eced5afdf6be6`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `request "openat2" (4294967196 ∷ 1 ∷ 24 ∷ []) (known.split_at.result.0.now ∷ HOW-value {𝓁} ∷ [])`
error: computed as far as they go, the two types differ only where one has `9` (expected) and the other has `1` (found)
```

## files_closes_file_twice

source: `91b0bb6246a9dca3`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ only where one has `known.close-2.io` (expected) and the other has `known.close.io` (found)
error: `fetch` has goals that its tactic doesn't prove
goal close-2-always, line 351 : AtEveryEvent (λ now. os-linux-close-io-always-as-written { } close.io now this-call file.result) (λ now. fetch-io-always-as-writ
```

## files_drops_last_byte

source: `e2ff94c1e54000bb`、Rattle: `c3ee4e107`

```
error: list a lemma about the terms that it did not look into, or the instance that you need, `grind (h a)` — `grind` found no proof.
error: `locate` has goals that its tactic doesn't prove
goal returns, line 268 : ⟦result ≡ specs.located size asked⟧ where size = args.size, asked = args.asked, result = match-asked.value
```

## files_follows_symlinks

source: `a2dc153080b5a8f8`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `request "openat2" (4294967196 ∷ 1 ∷ 24 ∷ []) (known.split_at.result.0.now ∷ HOW-value {𝓁} ∷ [])`
error: computed as far as they go, the two types differ only where one has `14` (expected) and the other has `10` (found)
```

## files_guesses_html

source: `a62c7184133e9236`、Rattle: `c3ee4e107`

```
error: `kind_of` has goals that its tactic doesn't prove
goal returns, line 81 : ⟦result.now ≡ specs.kind_of name.now⟧ where name = args.name, result = if-ends_with.value
```

## files_hidden_files

source: `07168dc902b97437`、Rattle: `c3ee4e107`

```
error: `is_file_name` has goals that its tactic doesn't prove
goal returns-then-name-eq46, line 40 : ⟦result ≡ specs.is_file_name name.now⟧ where name = args.name, result = ltb 0 len-then-name-eq46.result
```

## files_hides_error

source: `11d4f15884b3fa39`、Rattle: `c3ee4e107`

```
error: under `only` the hypotheses are just those that the goal binds: `cc` proves a path `a ≡ b` whose two ends have one type, and the goal `⊥` is not one. It 
error: this tuple has 5 components but its type has 2 (if a component of the type is itself a product, it is written as a tuple inside the tuple: `(a , (b , c))
```

## files_keeps_without_asking

source: `6257f49fda4c7c5c`、Rattle: `c3ee4e107`

```
error: `after_tag` has goals that its tactic doesn't prove
goal returns, line 203 : ⟦result.now ≡ specs.after_tag stays⟧ where stays = args.stays, result = if-stays.value
```

## files_leaks_on_error

source: `1d086646ef71976e`、Rattle: `c3ee4e107`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-is_none, line 351 : fetch-io-ensures-as-written { } io.old read_all-found.io (at_return this-call) args.name args.contents (option-Option-make
```

## files_misplaces_part

source: `80d0ab8c69da30f2`、Rattle: `c3ee4e107`

```
error: as printed, the two types differ only where one has `decimal known.args.stop ≡ ?1 this_target known` (expected), right after `take known.append-count-2.r
```

## files_not_beneath

source: `02879c72bd268160`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `request "openat2" (4294967196 ∷ 1 ∷ 24 ∷ []) (known.split_at.result.0.now ∷ HOW-value {𝓁} ∷ [])`
error: computed as far as they go, the two types differ only where one has `14` (expected) and the other has `6` (found)
```

## files_partial_as_whole

source: `cea4ae0752fb3984`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `PLAIN-value {𝓁}` (expected), at the start, and the other has `before_partial_kind` (found)
```

## files_sends_from_start

source: `dcdc337602a7b2ff`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `PARTIAL-value {𝓁}` (expected), at the start, and the other has `before_partial_kind` (found)
```

## files_short_tag

source: `759953e36f217d21`、Rattle: `c3ee4e107`

```
error: expected type `0 < known.loop-at.at`, but this has type `1 < known.loop-at.at`
error: `append_hex` has goals that its tactic doesn't prove
goal returns-clause-adds, line 179 : ⟦take result buffer.new ≡ take count buffer.old ++ specs.hex 16 value⟧ where buffer = args.buffer, count = args.count, valu
```

## files_slash_in_name

source: `6164fe0e8cedecb6`、Rattle: `c3ee4e107`

```
error: `is_file_byte` has goals that its tactic doesn't prove
goal returns, line 33 : ⟦result ≡ specs.is_file_byte byte⟧ where byte = args.byte, result = after-if-byte.value
```

## files_swaps_close

source: `855747b641e72931`、Rattle: `c3ee4e107`

```
error: `after_size` has goals that its tactic doesn't prove
goal returns, line 121 : ⟦result.now ≡ specs.after_size stays⟧ where stays = args.stays, result = if-not-stays.value
```

## files_swaps_times

source: `b5d03a7be40e399b`、Rattle: `c3ee4e107`

```
error: `write_tag` has goals that its tactic doesn't prove
goal returns, line 191 : ⟦place.new ≡ specs.tag_of size seconds nanoseconds⟧ where place = args.place, size = args.size, seconds = args.seconds, nanoseconds = a
```

## files_trusts_short_read

source: `254fd53b5c7f3808`、Rattle: `c3ee4e107`

```
error: `read_all` has goals that its tactic doesn't prove
goal returns-then-count-len, line 325 : read_all-io-ensures-as-written { } io.old read.io (at_return this-call) args.file args.contents (option-Option-make-Some
```

## files_unmodified_as_ok

source: `12168fc43b8be3b9`、Rattle: `c3ee4e107`

```
error: `build_unmodified` has goals that its tactic doesn't prove
goal returns, line 237 : ⟦take result page.new ≡ specs.not_modified tag.now stays⟧ where page = args.page, tag = args.tag, stays = args.stays, result = append_t
```

## files_whole_length

source: `87258d81e0457398`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two values differ only where one has `known.len` (found) and the other has `known.len-2` (required), in 9 places
```

## files_wrong_length

source: `bcc23e55f34cb33f`、Rattle: `c3ee4e107`

```
error: `append_decimal` has goals that its tactic doesn't prove
goal returns-clause-adds, line 109 : ⟦take result buffer.new ≡ take count buffer.old ++ specs.decimal number⟧ where buffer = args.buffer, count = args.count, nu
```

## journal_no_newline

source: `02b74e75a876b58f`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `32` (expected), right after `… (known.put-end-3.result + 1) (set known.borrow-put-3.new known.put-e
```

## journal_raw_escape

source: `4ca98bd63ef3aaba`、Rattle: `c3ee4e107`

```
error: `shown` has goals that its tactic doesn't prove
goal returns, line 34 : ⟦result ≡ specs.shown byte⟧ where byte = args.byte, result = if-byte-le126.value
```

## journal_raw_newline

source: `40f5e905c780848b`、Rattle: `c3ee4e107`

```
error: `shown` has goals that its tactic doesn't prove
goal returns, line 34 : ⟦result ≡ specs.shown byte⟧ where byte = args.byte, result = after-if-byte.value
```

## journal_whole_request

source: `2f4512505e69637e`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ only where one has `13` (expected) and the other has `0` (found)
```

## journal_wrong_status

source: `c80dcfc89721d776`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ only where one has `9` (expected) and the other has `8` (found)
```

## leak

source: `ab6a1c32098ffdfd`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `known.borrow-receive.new` (expected), at the start, and the other has `known.respond-response.resul
```

## listener_closes_twice

source: `0380914050742293`、Rattle: `c3ee4e107`

```
error: `impl-Connection-close` has goals that its tactic doesn't prove
goal close-2-always, line 133 : AtEveryEvent (λ now. os-linux-close-io-always-as-written { } close.io now this-call args.self.descriptor) (λ now. impl-Connectio
goal returns, line 133 : impl-Connection-close-io-ensures-as-written { } io.old close-2.io (at_return this-call) args.self { }
```

## listener_leaks_fd

source: `86f2474e5f30273a`、Rattle: `c3ee4e107`

```
error: `impl-Connection-close` has goals that its tactic doesn't prove
goal returns, line 131 : impl-Connection-close-io-ensures-as-written { } io.old io.old (at_return this-call) args.self { }
```

## listener_mixes

source: `9f1f55a3553ffac1`、Rattle: `c3ee4e107`

```
error: record `needs.impl-Connection-talk-known-15` has no field `respond`
error: as printed, the two types first differ where one has `known.respond.result.now` (expected), right after `Sent known.args.self.now.descriptor`, and the ot
```

## listener_no_deadline

source: `a93cd9b92c9e1c70`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ only where one has `5` (expected) and the other has `0` (found)
error: expected type `LimitsSending known.args.self.now.descriptor it.call`, but this has type `it.call.request ≡ request "setsockopt_sndtimeo" (known.args.self
error: expected type `LimitsSending known.args.self.now.descriptor known.setsockopt_sndtimeo-sending.ensures.io.0.call`
```

## listener_no_time_limit

source: `3871ad07b86a59b3`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.seconds-started.result`, and the o
error: as printed, the two types differ only where one has `known.seconds-now.result` (expected), right after `is_late known.seconds-started.result`, and the ot
```

## listener_reads_on

source: `b350998a52b6f6f4`、Rattle: `c3ee4e107`

```
error: record `needs.impl-Connection-receive-known-17` has no field `is_ready`
error: `needs.impl-Connection-receive-returns-then-is_ready-goal`: module `Rattle.listener_reads_on.crate.needs` has no `impl-Connection-receive-returns-then-is
error: `impl-Connection-receive` has goals that its tactic doesn't prove
goal returns-then-count-len, line 64 : impl-Connection-receive-io-ensures-as-written { } io.old read.io (at_return this-call) args.self args.buffer (option-Opti
```

## listener_restarts_clock

source: `eb0a24b071c5fdcf`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ only where one has `known.seconds-now.result` (expected) and the other has `known.loop-started.started` 
```

## listener_send_gives_up

source: `19e8b3c975e280a3`、Rattle: `c3ee4e107`

```
error: `impl-Connection-send` has goals that its tactic doesn't prove
goal returns-then-count-len, line 89 : impl-Connection-send-io-ensures-as-written { } io.old write.io (at_return this-call) args.self args.response { }
```

## listener_send_no_time_limit

source: `decc13dbee8245ea`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `known.seconds-now.result` (expected), right after `is_late known.seconds-started.result`, and the o
error: as printed, the two types differ only where one has `known.seconds-now.result` (expected), right after `is_late known.seconds-started.result`, and the ot
```

## listener_send_restarts_clock

source: `c2bb0f791e3ee4df`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ only where one has `known.seconds-started.result` (expected) and the other has `known.loop-count.started
```

## listener_send_starts_over

source: `d94d785e7d79d50a`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ only where one has `(drop known.loop-count.count known.args.response.now)` (expected) and the other has 
```

## listener_silent_timeout

source: `508a959f86c89755`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types are `(x : List Exchange) × (x' : Exchange) × Path (List Exchange) (x ++ x' ∷ []) (known.loop-started.…[1399 byt
```

## listener_writes_listener

source: `a4978fcfd658812e`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `known.args.self.now.descriptor` (expected), right after `Writes`, and the other has `known.args.oth
```

## log_secretly

source: `fbbd3eacf09fbdc8`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `known.receive-count.io` (expected), right after `WritesOn 1 known.respond-response.result.now`, and
error: as printed, the two types first differ where one has `(io_after {𝓁} (no_events {𝓁}) known.receive-count.io).new` (expected), right after `WritesOn 1 know
error: `main` has goals that its tactic doesn't prove
goal write-always, line 77 : AtEveryEvent (λ now. io-write-io-always-as-written { } receive-count.io now this-call 2 { now = (&main-string-0).now; }) (λ now. ma
```

## no_bound_check

source: `0a113e919666bb5b`、Rattle: `c3ee4e107`

```
error: `omega`: the goal does not follow from what it read. All of that holds, and the goal fails, at `known.count.result` = 4096, `known.len.result` = 4096, `l
error: expected type `◌≡◌ {?ℓ5} {A = ?1 this_target known way} (?2 this_target known way) (?3 this_target known way)`, but this has type `known.len.result < kno
```

## no_heap_bad

source: `b21c105882c752ed`、Rattle: `c3ee4e107`

```
error: `has_end` has goals that its tactic doesn't prove
goal with_capacity-copy-allowed, line 20 : DoesNoMore (vec-impl-Vec-T-with_capacity-allows ℕ this-call 16) (has_end-allows this-call args.input)
goal drop-allowed, line 21 : DoesNoMore (mem-drop-allows (vec-Vec-Value ℕ alloc-Global-Value) (vec-impl-Drop-for-Vec-T-A-members ℕ alloc-Global-Value (ops-impl-
```

## read_file

source: `e84fcac956e43ac0`、Rattle: `c3ee4e107`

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

source: `ed2b1fe8062373ed`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `known.split_at-2.result.0.now` (expected), at the start, and the other has `known.respond-response.
```

## request_any_host_value

source: `057afb9d4cdbd915`、Rattle: `c3ee4e107`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 326 : ⟦result ≡ specs.take_header host length (header.name.now, header.value.now)⟧ where host = args.host, length = args.length, header = arg
```

## request_any_unit

source: `d80f6e2c8c73fc0b`、Rattle: `c3ee4e107`

```
error: `byte_range` has goals that its tactic doesn't prove
goal returns-then-len-eq0, line 552 : ⟦result ≡ specs.byte_range value.now⟧ where value = args.value, result = match-content_length.value
goal returns-then-len-eq0-2, line 561 : ⟦result ≡ specs.byte_range value.now⟧ where value = args.value, result = option-Option-make-Some (TupleOf (cons (option-
goal returns, line 566 : ⟦result ≡ specs.byte_range value.now⟧ where value = args.value, result = match-content_length-3.value
```

## request_chunked

source: `3ec2914c0e90b996`、Rattle: `c3ee4e107`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 323 : ⟦result ≡ specs.take_header host length (header.name.now, header.value.now)⟧ where host = args.host, length = args.length, header = arg
```

## request_control_bytes

source: `28ecaa1cf2fb332f`、Rattle: `c3ee4e107`

```
error: `is_target` has goals that its tactic doesn't prove
goal loop-byte-preserved, line 90 : is_target.loop-byte { this-call = this-call; args = args; bytes = args.bytes; byte-iterator = borrow-next.new; byte-iterator
```

## request_empty_method

source: `25d904b8f34e5d2a`、Rattle: `c3ee4e107`

```
error: `is_method` has goals that its tactic doesn't prove
goal returns, line 83 : ⟦result ≡ specs.is_method bytes.now⟧ where bytes = args.bytes, result = true
```

## request_exact_case

source: `39641fb7920c224c`、Rattle: `c3ee4e107`

```
error: `needs.same_name-returns-then-lower-lower-goal`: module `Rattle.request_exact_case.crate.needs` has no `same_name-returns-then-lower-lower-goal` that can
error: record `needs.same_name-known-10` has no field `lower`
error: `same_name` has goals that its tactic doesn't prove
goal returns-then-one-other, line 194 : ⟦result ≡ specs.same_name one.now other.now⟧ where one = args.one, other = args.other, result = false
```

## request_first_of_two

source: `746ec599958398cc`、Rattle: `c3ee4e107`

```
error: `lone` has goals that its tactic doesn't prove
goal rows-preserved, line 593 : lone.rows { this-call = this-call; args = args; headers = args.headers; name = args.name; rest = in-Some-next_header.field-0.1; 
```

## request_first_row_only

source: `b475e6b2ea8488a1`、Rattle: `c3ee4e107`

```
error: `stays_open` has goals that its tactic doesn't prove
goal returns-then-len-len, line 453 : ⟦result ≡ specs.stays_open input.now⟧ where input = args.input, result = true
```

## request_first_tag_only

source: `318a63cb20fc28f7`、Rattle: `c3ee4e107`

```
error: expected type `◌≡◌ {?ℓ9} {A = ?5 this_target known} (?6 this_target known) (?7 this_target known)`, but this has type `known.len.result ≤ known.len-2.res
error: expected type `known.len.result ≢ known.len-2.result`, but this has type `known.len-2.result < known.len.result`
```

## request_forgets_body

source: `76b2b6166f73e036`、Rattle: `c3ee4e107`

```
error: `finish` has goals that its tactic doesn't prove
goal returns, line 340 : ⟦result ≡ specs.add_to used (specs.conclude host length)⟧ where host = args.host, length = args.length, used = args.used, result = opti
```

## request_if_match_as_none

source: `43f228ee2f5bd57f`、Rattle: `c3ee4e107`

```
error: `lacks_tag` has goals that its tactic doesn't prove
goal returns, line 536 : ⟦result ≡ specs.lacks_tag input.now tag.now⟧ where input = args.input, tag = args.tag, result = match-tag_in.value
```

## request_if_match_takes_weak

source: `2c58761453299592`、Rattle: `c3ee4e107`

```
error: `is_this` has goals that its tactic doesn't prove
goal returns, line 464 : ⟦result ≡ specs.is_this weak tag.now item.now⟧ where weak = args.weak, tag = args.tag, item = args.item, result = eq.result
```

## request_ignores_close

source: `8445231122f12f3d`、Rattle: `c3ee4e107`

```
error: `allows_next` has goals that its tactic doesn't prove
goal returns, line 433 : ⟦result ≡ specs.allows_next (header.name.now, header.value.now)⟧ where header = args.header, result = true
```

## request_ignores_if_range

source: `81d80446f0798764`、Rattle: `c3ee4e107`

```
error: `asks_range` has goals that its tactic doesn't prove
goal returns-then-not-is_same_file, line 610 : ⟦result ≡ specs.asks_range input.now tag.now⟧ where input = args.input, tag = args.tag, result = option-Option-ma
goal returns, line 615 : ⟦result ≡ specs.asks_range input.now tag.now⟧ where input = args.input, tag = args.tag, result = after-match-lone.value
```

## request_last_row_only

source: `ab9b14391ca1b65e`、Rattle: `c3ee4e107`

```
error: `tag_in` has goals that its tactic doesn't prove
goal rows-preserved, line 515 : tag_in.rows { this-call = this-call; args = args; name = args.name; weak = args.weak; input = args.input; tag = args.tag; line =
```

## request_line_feed_only

source: `24124700b3898174`、Rattle: `c3ee4e107`

```
error: `parse_header` has goals that its tactic doesn't prove
goal returns, line 175 : ⟦elim result [ Some it ↦ specs.parse_header row.now ≡ Some (it.name.now, it.value.now) | None ↦ specs.parse_header row.now ≡ None ]⟧ wh
```

## request_no_host

source: `62b5ce9ed668ad59`、Rattle: `c3ee4e107`

```
error: `finish` has goals that its tactic doesn't prove
goal returns, line 337 : ⟦result ≡ specs.add_to used (specs.conclude host length)⟧ where host = args.host, length = args.length, used = args.used, result = matc
```

## request_no_version

source: `f0b3512c612c13cb`、Rattle: `c3ee4e107`

```
error: `parse_line` has goals that its tactic doesn't prove
goal returns, line 115 : ⟦elim result [ Some it ↦ specs.parse_line input.now ≡ Some (it.method.now, it.target.now, it.rest.now) | None ↦ specs.parse_line input.
```

## request_out_of_bounds

source: `5c36bffc16a72e80`、Rattle: `c3ee4e107`

```
error: `is_target` has goals that its tactic doesn't prove
goal in_bounds-bytes, line 95 : 0 < (length args.bytes.now)
```

## request_overflow

source: `970732b9442fedab`、Rattle: `c3ee4e107`

```
error: `needs.content_length-returns-then-number-gt1000000000000000-goal`: module `Rattle.request_overflow.crate.needs` has no `content_length-returns-then-numb
error: `content_length` has goals that its tactic doesn't prove
goal loop-digit-preserved, line 292 : content_length.loop-digit { this-call = this-call; args = args; value = args.value; digits = word-digits.result; number = 
```

## request_query_space

source: `da302151013f30e6`、Rattle: `c3ee4e107`

```
error: `is_target` has goals that its tactic doesn't prove
goal loop-byte-preserved, line 90 : is_target.loop-byte { this-call = this-call; args = args; bytes = args.bytes; byte-iterator = borrow-next.new; byte-iterator
```

## request_refuses_dash

source: `95f4358331196c8d`、Rattle: `c3ee4e107`

```
error: `is_method` has goals that its tactic doesn't prove
goal returns-else-byte, line 80 : ⟦result ≡ specs.is_method bytes.now⟧ where bytes = args.bytes, result = false
```

## request_refuses_weak

source: `1210a5e6ca6d7d96`、Rattle: `c3ee4e107`

```
error: `is_this` has goals that its tactic doesn't prove
goal returns, line 464 : ⟦result ≡ specs.is_this weak tag.now item.now⟧ where weak = args.weak, tag = args.tag, item = args.item, result = eq.result
```

## request_reversed_range

source: `427bf895d0741ef5`、Rattle: `c3ee4e107`

```
error: `byte_range` has goals that its tactic doesn't prove
goal returns, line 566 : ⟦result ≡ specs.byte_range value.now⟧ where value = args.value, result = match-content_length-3.value
```

## request_skips_bad_row

source: `222aea7dd39b2834`、Rattle: `c3ee4e107`

```
error: record `needs.read_headers-known-15` has no field `in-Some` (did you mean `in-None`?)
error: `read_headers` has goals that its tactic doesn't prove
goal rows-preserved-2, line 371 : read_headers.rows { this-call = this-call; args = args; input = args.input; start = args.start; rest = after-rest-2.result; us
goal rows-smaller-2, line 371 : (read_headers.rows-measure { args = { input = args.input.now; start = args.start; }; input = args.input.now; rest = after-rest-2
```

## request_space_in_name

source: `528c3b793832a1c9`、Rattle: `c3ee4e107`

```
error: `is_name_byte` has goals that its tactic doesn't prove
goal returns, line 134 : ⟦result ≡ specs.is_name_byte byte⟧ where byte = args.byte, result = after-if-byte.value
```

## request_star_among_tags

source: `d5693be25a3ca518`、Rattle: `c3ee4e107`

```
error: `is_this` has goals that its tactic doesn't prove
goal returns, line 464 : ⟦result ≡ specs.is_this weak tag.now item.now⟧ where weak = args.weak, tag = args.tag, item = args.item, result = after-if-eq.value
```

## request_swapped

source: `5d0d54d1b5d3e129`、Rattle: `c3ee4e107`

```
error: list a lemma about the terms that it did not look into, or the instance that you need, `grind (h a)` — `grind` found no proof.
error: `parse` has goals that its tactic doesn't prove
goal returns-clause-computed, line 399 : ⟦elim result [ Some it ↦ specs.parse input.now ≡ Some (it.method.now, it.target.now, it.size) | None ↦ specs.parse inpu
```

## request_tag_by_prefix

source: `c35ba7dc2e2fb5fe`、Rattle: `c3ee4e107`

```
error: `is_this` has goals that its tactic doesn't prove
goal returns, line 464 : ⟦result ≡ specs.is_this weak tag.now item.now⟧ where weak = args.weak, tag = args.tag, item = args.item, result = starts_with-2.result
```

## request_two_hosts

source: `d0c26fc675122538`、Rattle: `c3ee4e107`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 326 : ⟦result ≡ specs.take_header host length (header.name.now, header.value.now)⟧ where host = args.host, length = args.length, header = arg
```

## request_two_lengths

source: `3b204083aa445a35`、Rattle: `c3ee4e107`

```
error: `take_header` has goals that its tactic doesn't prove
goal returns, line 326 : ⟦result ≡ specs.take_header host length (header.name.now, header.value.now)⟧ where host = args.host, length = args.length, header = arg
```

## request_unfinished

source: `2148fc82e359f594`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ only where one has `known.finish.result` (expected) and the other has `none` (found)
error: record `needs.read_headers-known-10` has no field `finish`
```

## request_zero_in_value

source: `e3e9da6b23d65d8a`、Rattle: `c3ee4e107`

```
error: `is_value` has goals that its tactic doesn't prove
goal loop-byte-preserved, line 151 : is_value.loop-byte { this-call = this-call; args = args; bytes = args.bytes; byte-iterator = borrow-next.new; byte-iterator
```

## web_file_always_unmodified

source: `43ac4bda132470e0`、Rattle: `c3ee4e107`

```
error: `fetch` has goals that its tactic doesn't prove
goal returns-then-names_tag-clause-right, line 238 : ⟦specs.IsRight request.now (specs.found_as result tag.new)⟧ where request = args.request, tag = args.tag, r
```

## web_file_follows_symlinks

source: `743ec7f780c2870b`、Rattle: `c3ee4e107`

```
error: computed as far as they go, the two types differ only where one has `526592` (expected) and the other has `657664` (found)
error: as printed, the two types differ only where one has `657664` (expected), right after `IsOpenWith`, and the other has `526592` (found)
error: as printed, the two types first differ where one has `657664` (expected), right after `IsOpenWith`, and the other has `526592` (found)
```

## web_file_forgets_listener

source: `90d5d78d3d6d5796`、Rattle: `c3ee4e107`

```
error: `needs.main-epoll_ctl_mod-requires-goal`: module `Rattle.web_file_forgets_listener.crate.needs` has no `main-epoll_ctl_mod-requires-goal` that can be nam
error: `needs.main-epoll_ctl_mod-always-goal`: module `Rattle.web_file_forgets_listener.crate.needs` has no `main-epoll_ctl_mod-always-goal` that can be named f
error: `main` has goals that its tactic doesn't prove
goal epoll_ctl_del-always, line 490 : AtEveryEvent (λ now. os-linux-epoll_ctl_del-io-always-as-written { } loop-number.io now this-call in-Some.field-0.1 2 in-S
```

## web_file_opens_unasked

source: `4a32a7651c289457`、Rattle: `c3ee4e107`

```
error: as printed, the two types differ only where one has `104 ∷ 101 ∷ 108 ∷ 108 ∷ 111 ∷ 46 ∷ 104 ∷ 116 ∷ 109 ∷ 108 ∷ [], known.in-Some-wanted.field-0.1`
error: as printed, the two types first differ where one has `way.in-Some-wanted.field-0.0.now` (expected), right after `… ) known.in-Some.is known.next.ensures.
```

## web_file_outside_as_whole

source: `7bc7c792d272476f`、Rattle: `c3ee4e107`

```
error: `answer_file` has goals that its tactic doesn't prove
goal returns, line 291 : ⟦result.now ≡ specs.file_answer stays request.now name.now with_body (specs.found_as found tag.now)⟧ where stays = args.stays, request 
```

## web_file_sends_from_start

source: `2d79f30e80440ca4`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `0` (expected), right after `length (drop`, and the other has `known.loop-start.start` (found)
error: as printed, the two types differ only where one has `drop 0 known.args.response.now ≡ ?2 this_target generics known` (expected), right after `take known.
error: computed as far as they go, the two values differ only where one has `known.args.response.now` (found) and the other has `(drop known.loop-start.start kn
```

## web_file_stays_after_cut

source: `5b101291fe398956`、Rattle: `c3ee4e107`

```
error: `send` has goals that its tactic doesn't prove
goal returns-else-is_late, line 308 : (send-clauses generics.File-ghosts args.connection args.response args.stays).ensures true
```

## wrong_length

source: `19c0dc8ed254c3cc`、Rattle: `c3ee4e107`

```
error: as printed, the two types first differ where one has `pages-HOME-value {𝓁}` (expected), at the start, and the other has `home` (found)
```
