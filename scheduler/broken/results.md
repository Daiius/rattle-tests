# 壊した版の検査結果

check.sh が書き出す（手で直さない）。

## mismatch

source: `a8c0c46c83f941f7`、Rattle: `f3536f265`

```
error: `wake` has goals that its tactic doesn't prove
goal returns, line 30 : ⟦result ≡ specs.wake state⟧ where state = args.state, result = match-state.value
```
