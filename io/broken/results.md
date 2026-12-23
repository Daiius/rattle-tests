# 壊した版の検査結果

check.sh が書き出す（手で直さない）。

## sneaky_write

source: `78c369d1708b540b`、Rattle: `df89cfd5c`

```
error: computed as far as they go, the two sides are `Path Bool (all is_read known.write.io) true` (left) and `Path Bool (all is_read known.io.old) true` (right
error: `scan` has goals that its tactic doesn't prove
goal write-always, line 12 : AtEveryEvent (λ now. io-write-io-always-as-written { } io.old now this-call 1 { now = (&scan-string-0).now; }) (λ now. scan-io-alwa
```
