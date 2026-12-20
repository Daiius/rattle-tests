# 壊した版の検査結果

check.sh が書き出す（手で直さない）。Rattle の commit は `3237c1496bb7566637d2bacf51c67d8c984d4e56`。

## driver_claims_all

source: `c138bc84397bb567`

```
error: computed as far as they go, the two types differ only where one has `way.in-Ok-write.field-0` (expected) and the other has `known.args.errand.size` (foun
```

## driver_forgets_taking

source: `9fd4335fc3982dce`

```
error: `impl-Driver-take-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 175 : Mailbox-invariant-as-written { phase = Phase-make-Asked in-Asked.field-0; told = args.parameter-1.old.told; done = borrow-ra
```

## driver_hides_failure

source: `6c7bc3deccb70dce`

```
error: computed as far as they go, the two types differ only where one has `0` (expected) and the other has `1` (found)
```

## driver_keeps_answer

source: `ee74c3968ea38fbb`

```
error: `impl-Stream-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal invariant_of-state, line 151 : Mailbox-invariant-as-written { phase = Phase-make-Done in-Done.field-0; told = borrow-settle.new; done = args.parameter-1.ol
```

## driver_makes_up

source: `7fa23bf781967248`

```
error: `impl-Stream-collect-closure-1-FnOnce-call_once` has goals that its tactic doesn't prove
goal returns-else-phase, line 159 : ⟦key : (state.new.told.name ≡ state.old.told.name) × (state.new.done ≡ state.old.done); name : told.new.name ≡ told.old.name
```

## driver_twice

source: `4145def0c7d8f648`

```
error: `impl-Driver-2-work` has goals that its tactic doesn't prove
goal perform-answer-always, line 300 : AtEveryEvent (λ now. perform-io-always-as-written { } perform.io now this-call args.descriptor in-Some.field-0) (λ now. i
goal returns, line 301 : impl-Driver-2-work-io-ensures-as-written { } io.old perform-answer.io (at_return this-call) args.self args.descriptor { }
```

## driver_wrong_bytes

source: `8d00f4128d856a8a`

```
error: computed as far as they go, the two types differ only where one has `known.args.errand.bytes` (expected) and the other has `(replicate {A = ℕ} 64 0)` (fo
error: as printed, the two types differ only where one has `known.args.errand.bytes` (expected), right after `known.split_at-wanted.result.0.now ≡ take known.ar
```

## echo_claims_whole

source: `bafa1150aa4f8760`

```
error: expected type `false ≡ true`, but this has type `true ≡ true`
```

## echo_greets

source: `9c6cf515365dfea5`

```
error: `echo` has goals that its tactic doesn't prove
goal loop-answer-init, line 25 : echo.loop-answer { this-call = this-call; args = args; stream = borrow-write.new; stream-initial = borrow-write.new; target = t
```

## echo_other_connection

source: `7ecf134e4e2dc90c`

```
error: `serve` has goals that its tactic doesn't prove
goal run-stream-always, line 48 : AtEveryEvent (λ now. impl-Driver-2-run-io-always-as-written echo-future-Value (TupleOf (cons Stream-Value (cons Bool nil))) ec
goal returns, line 50 : serve-io-ensures-as-written { } io.old run-stream.io (at_return this-call) args.descriptor run-stream.result.1
```

## echo_repeats

source: `5069e20790c61ece`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `0` (expected), right after `known.loop-start.stream.talk.sent ++ take known.await-count.result (dro
```

## echo_skips

source: `22c2529c5e5a54cd`

```
error: under `only` the hypotheses are just those that the goal binds: `omega`: the goal does not follow from what it read. All of that holds, and the goal fail
error: as printed, the two types first differ where one has `(known.await-count.result + 1)` (expected), right after `… known.split_at-arrived.result.0.now) ++ 
```

## pieces_writes_thrice

source: `3012d848835f295a`

```
error: `twice` has goals that its tactic doesn't prove
goal write-3-requires-clause-allowed, line 36 : ⟦specs.fs.MayDo allows (file self.old).session (specs.fs.IsWrite (file self.old).descriptor bytes.now)⟧ where se
goal returns, line 36 : (twice-clauses generics.T.Value generics.T-Logged args.file args.one args.two).ensures { }
```
