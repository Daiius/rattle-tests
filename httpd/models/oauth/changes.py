"""この model の間違い。道具は `../gaps.py`。1 つは (名前, 元, 変えた後, 足す定義（なければ省ける）, ほかにも変えるなら (元, 変えた後, 足す定義)..)。"""
LAWS = [str(it) for it in range(1, 13)]
TESTS = ["misses"]
PROOF = "History"
BEFORE = "abbrev pub starting :"

CALL = "(out 0 none [] [] [] ((code, verifier) ∷ []) []) (server (without_state state begun) (at ∷ asking) sessions)"
OK = "result (out 200 none [] [] (value ∷ []) [] []) (server begun (not_asking at asking) (make_room user sessions ++ session value user ∷ []))"
CHANGES = [
    ("どの browser からの callback も受ける（login CSRF）", "eqb state named && same_browser sent browser", "eqb state named"),
    ("`state` を見ず、browser だけで決める", "eqb state named && same_browser sent browser", "same_browser sent browser"),
    ("cookie がなければ、browser を確かめない", "same_browser none _ = false", "same_browser none _ = true"),
    ("`state` を使っても捨てない", CALL, CALL.replace("(without_state state begun)", "begun")),
    ("`state` は、答えが来るまで使えるままにする", CALL, CALL.replace("(without_state state begun)", "begun"), "", (OK, OK.replace("server begun", "server (newest begun)"), "")),
    ("callback が 1 つ来ると、全員の途中の login を捨てる", CALL, CALL.replace("(without_state state begun)", "[]")),
    ("間違った callback が来ると、途中の login をすべて捨てる", "calling _ none _ _ it = result (refusal 401) it", "calling _ none _ _ (server _ asking sessions) = result (refusal 401) (server [] asking sessions)"),
    ("間違った browser なら 403 と答える", "calling _ none _ _ it = result (refusal 401) it", "calling _ none state _ (server begun asking sessions) = result (refusal (cond (leb 1 (size (without_state state begun))) 403 401)) (server begun asking sessions)"),
    ("verifier を、provider への address に書く", "(state, challenge verifier)", "(state, verifier)"),
    ("`state` を、login 用の cookie にも使う", "(browser ∷ []) [] [] []) (server (newest begun ++ waiting state browser", "(state ∷ []) [] [] []) (server (newest begun ++ waiting state state"),
    ("答えの番号を確かめない", "cond (is_asking at asking)", "cond true"),
    ("同じ答えを 2 度受け取れる", OK, OK.replace("(not_asking at asking)", "asking")),
    ("知らない subject を、利用者 1 とみなす", "user_of [] (some _) = none", "user_of [] (some _) = some 1"),
    ("失敗の答えを、利用者 1 とみなす", "user_of _ none = none", "user_of _ none = some 1"),
    ("subject を見ず、最初の利用者にする", "cond (eqb subject sent) (some user)", "cond true (some user)"),
    ("session の値に `state` を使う", OK, OK.replace("value", "at")),
    ("session の値をログに書く", "(value ∷ []) [] [])", "(value ∷ []) [] (value ∷ []))"),
    ("code をログに書く", "((code, verifier) ∷ []) [])", "((code, verifier) ∷ []) (code ∷ []))"),
    ("verifier をログに書く", "((code, verifier) ∷ []) [])", "((code, verifier) ∷ []) (verifier ∷ []))"),
    ("login 用の cookie をログに書く", "(browser ∷ []) [] [] [])", "(browser ∷ []) [] [] (browser ∷ []))"),
    ("別の site から login を始められる", "starting elsewhere _ it = result (refusal 401) it", "starting elsewhere fresh it = starting_here fresh it", "abbrev pub starting_here : Fresh → Server → Result\nstarting_here (drawn state browser verifier _) (server begun asking sessions) =\n  result (out 303 none ((state, challenge verifier) ∷ []) (browser ∷ []) [] [] []) (server (newest begun ++ waiting state browser verifier ∷ []) asking sessions)"),
    ("別の site から logout させられる", "leaving elsewhere _ it = result (refusal 401) it", "leaving elsewhere value (server begun asking sessions) = result (refusal 401) (server begun asking (without value sessions))"),
    ("logout しても session が残る", "(server begun asking (without value sessions))", "(server begun asking sessions)"),
    ("logout で、全員の session が終わる", "(server begun asking (without value sessions))", "(server begun asking [])"),
    ("新しい login で、全員の session が終わる", "(make_room user sessions ++", "([] ++"),
    ("途中の login に上限がない", "(newest begun ++", "(begun ++"),
    ("session に上限がない", "(make_room user sessions ++", "(sessions ++"),
    ("いっぱいのとき、新しい login を始めない", "(server (newest begun ++ waiting state browser verifier ∷ []) asking sessions)", "(server (cond (leb most_begun (size begun)) begun (begun ++ waiting state browser verifier ∷ [])) asking sessions)"),
    ("login の途中で別の人が始めると、前の login を捨てる", "(newest begun ++", "([] ++"),
    ("answer が来ても session を表に入れない", " ++ session value user ∷ [])", ")"),
    ("答えを待つ間は 1 つしか覚えない（後の callback が前のものを消す）", "(at ∷ asking)", "(at ∷ [])"),
    ("session が 1 回しか使えない", "visiting (owner sessions value) (server begun asking sessions)", "visiting (owner sessions value) (server begun asking (without value sessions))"),
    ("断った callback の本文に `state` を書く", "calling _ none _ _ it = result (refusal 401) it", "calling _ none state _ it = result (out 401 none [] [] [] [] (state ∷ [])) it"),
]
