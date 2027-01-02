"""この model の間違い。道具は `../gaps.py`。1 つは (名前, 元, 変えた後, 足す定義, ほかにも変えるなら (元, 変えた後, 足す定義)..)。"""
LAWS = ["1", "2", "3", "4", "5", "6", "7", "9", "10", "11", "8"]
TESTS = ["misses", "misses_8"]  # `src/Inputs.antt` の、反例の一覧。misses_8 は law 8 だけのもの
PROOF = "Alone"  # 証明のある file
BEFORE = "abbrev pub adding :"  # 足す定義を置く所

ONE = "answer_to id (one place) notes = result (at (view id notes) place) notes"
LIST = "answer_to id whole notes = result (reply 200 (view id notes) true) notes"
ROOM = "(cond (leb (suc (length (view id notes))) most_notes)"
MADE = "(result (reply 201 ((length (view id notes) ∷ []) ∷ []) true) (notes ++ note id words ∷ []))"
NOBODY = "admit nobody _ notes = result (reply 401 [] true) notes"
VIEW = "view id (note owner words ∷ rest) = cond (eqb owner id) (words ∷ view id rest) (view id rest)"
# 全員の note と、全体での番号で 1 件を引く関数（間違いを書くための部品）
ALL = "\n\nabbrev all_words : List Note → List Bytes\nall_words [] = []\nall_words (note _ words ∷ rest) = words ∷ all_words rest\n"
PLACE = ("\n\nabbrev at_all : User → List Note → ℕ → Reply\nat_all _ [] _ = reply 404 [] true\n"
         "at_all id (note owner words ∷ _) zero = cond (eqb owner id) (reply 200 (words ∷ []) true) (reply WRONG [] true)\n"
         "at_all id (_ ∷ rest) (suc place) = at_all id rest place\n")
CHANGES = [
    ("持ち主を確かめずに全員の一覧を返す", LIST, LIST.replace("view id notes", "all_words notes"), ALL),
    ("持ち主を確かめずに 1 件を返す", ONE, ONE.replace("view id notes", "all_words notes"), ALL),
    ("番号を全体の通し番号にする（他人のものは 404）", ONE, "answer_to id (one place) notes = result (at_all id notes place) notes", PLACE.replace("WRONG", "404")),
    ("他人のものには 403 を返す", ONE, "answer_to id (one place) notes = result (at_all id notes place) notes", PLACE.replace("WRONG", "403")),
    ("追加の応答で、全体の件数を番号として返す", MADE, MADE.replace("length (view id notes)", "length notes"), ""),
    ("上限を、全員の合計で数える", ROOM, ROOM.replace("view id notes", "notes"), ""),
    ("一覧に、全体の件数を付ける", LIST, LIST.replace("(view id notes)", "((length notes ∷ []) ∷ view id notes)"), ""),
    ("認証なしでも追加できる（利用者 1 として）", NOBODY, "admit nobody (add words) notes = adding 1 words notes\nadmit nobody whole notes = result (reply 401 [] true) notes\nadmit nobody (one _) notes = result (reply 401 [] true) notes\nadmit nobody unknown notes = result (reply 401 [] true) notes", ""),
    ("401 を返すが、追加はしてしまう", NOBODY, "admit nobody ask notes = drop_reply (answer_to 1 ask notes)", "\n\nabbrev drop_reply : Result → Result\ndrop_reply (result _ notes) = result (reply 401 [] true) notes\n"),
    ("401 に、note の件数を付ける", NOBODY, NOBODY.replace("401 []", "401 ((length notes ∷ []) ∷ [])"), ""),
    ("認証なしでも、知らない path には 404", NOBODY, "admit nobody unknown notes = result (reply 404 [] true) notes\nadmit nobody whole notes = result (reply 401 [] true) notes\nadmit nobody (one _) notes = result (reply 401 [] true) notes\nadmit nobody (add _) notes = result (reply 401 [] true) notes", ""),
    ("ほかの利用者の note として追加する", "(notes ++ note id words ∷ [])", "(notes ++ note (suc id) words ∷ [])", ""),
    ("追加すると、ほかの利用者の note が消える", "(notes ++ note id words ∷ [])", "(mine id notes ++ note id words ∷ [])", "\n\nabbrev mine : User → List Note → List Note\nmine _ [] = []\nmine id (note owner words ∷ rest) = cond (eqb owner id) (note owner words ∷ mine id rest) (mine id rest)\n"),
    ("一覧を読むと、note が全部消える", LIST, LIST[:-5] + "[]", ""),
    ("一覧を読むと、自分の note だけ消える", LIST, LIST[:-5] + "(theirs id notes)", "\n\nabbrev theirs : User → List Note → List Note\ntheirs _ [] = []\ntheirs id (note owner words ∷ rest) = cond (eqb owner id) (theirs id rest) (note owner words ∷ theirs id rest)\n"),
    ("一覧がいつも空", LIST, LIST.replace("(view id notes)", "[]"), ""),
    ("一覧の順を逆にする", VIEW, VIEW.replace("(words ∷ view id rest)", "(view id rest ++ words ∷ [])"), ""),
    ("1 件がいつも 404", ONE, "answer_to id (one place) notes = result (reply 404 [] true) notes", ""),
    ("番号が 1 つずれる", ONE, ONE.replace("place) notes)", "(suc place)) notes").replace("(at (view id notes) place)", "(at (view id notes) (suc place))"), ""),
    ("追加をいつも断る", ROOM, "(cond false", ""),
    ("追加に成功と答えて、何も足さない", "(notes ++ note id words ∷ [])", "notes", ""),
    ("追加を断ると答えて、足してしまう", "(result (reply 409 [] true) notes)", "(result (reply 409 [] true) (notes ++ note id words ∷ []))", ""),
    ("2 回足す", "(notes ++ note id words ∷ [])", "(notes ++ note id words ∷ note id words ∷ [])", ""),
    ("先頭に足す", "(notes ++ note id words ∷ [])", "(note id words ∷ notes)", ""),
    ("件数の上限がない", ROOM, "(cond true", ""),
    ("大きさの上限がない", "(leb (length words) most_bytes)", "true", ""),
    ("追加の応答の番号が、いつも 0", MADE, MADE.replace("(length (view id notes) ∷ [])", "(0 ∷ [])"), ""),
    ("知らない path に、自分の note を返す", "answer_to _ unknown notes = result (reply 404 [] true) notes", "answer_to id unknown notes = result (reply 200 (view id notes) true) notes", ""),
    ("token の先頭が合えばよい", "same [] (_ ∷ _) = false", "same [] (_ ∷ _) = true", ""),
    ("2 つある `Authorization` の最初を使う", "who _ (_ ∷ _ ∷ _) = nobody", "who _ (unread ∷ _ ∷ _) = nobody\nwho keys (bearer sent ∷ _ ∷ _) = holder keys sent", ""),
    ("知らない token を、利用者 1 とみなす", "holder [] _ = nobody", "holder [] _ = user 1", ""),
    ("`no-store` を 1 件の応答に付けない", "reply 200 (words ∷ []) true", "reply 200 (words ∷ []) false", ""),
    ("`no-store` を 401 に付けない", "admit nobody _ notes = result (reply 401 [] true)", "admit nobody _ notes = result (reply 401 [] false)", ""),
    ("`no-store` を追加の応答に付けない", MADE, MADE.replace("true", "false"), ""),
    ("同じ token が 2 回出てもよい", "cond (same token other) false (is_new token rest)", "is_new token rest", ""),
    ("短い token もよい", "leb least_token (length token) && ", "", ""),
    ("利用者が 1 人のときしか起動しない", "&& starts rest", "&& starts rest && leb (length rest) 0", ""),
]
