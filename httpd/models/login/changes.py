"""この model の間違い。道具は `../gaps.py`。1 つは (名前, 元, 変えた後, 足す定義, ほかにも変えるなら (元, 変えた後, 足す定義)..)。"""
LAWS = [str(it) for it in range(1, 13)]
TESTS = ["misses"]
PROOF = "History"
BEFORE = "abbrev pub holder :"

MADE = "result (reply 201 nobody (fresh ∷ []) [] []) (make_room id sessions ++ session fresh id ∷ [])"
COOKIE_LOGIN = "logging_in _ _ (cookie _) sessions = refused 401 sessions"
OUT = "(result (reply 204 nobody [] [] []) (without value sessions))"
READ = "reading (user id) sessions = result (reply 200 (user id) [] [] []) sessions"
ADD = "adding (user id) proof from_ sessions = cond (may_change proof from_) (result (reply 200 (user id) [] [] []) sessions) (refused 403 sessions)"
TWO = "who _ _ (two_cookies _ _) = nobody"
MIX = "who _ _ (bearer_and_cookie _ _) = nobody"
NOBODY = "reading nobody sessions = refused 401 sessions"
DISPATCH = "respond keys sessions _ (request proof _ read) = reading (who keys sessions proof) sessions"
VALUES = "\nabbrev values : List Session → List Bytes\nvalues [] = []\nvalues (session value _ ∷ rest) = value ∷ values rest\n"
SENT = "\nabbrev sent : Proof → List Bytes\nsent nothing = []\nsent (bearer token) = token ∷ []\nsent (cookie value) = value ∷ []\nsent (two_cookies value _) = value ∷ []\nsent (bearer_and_cookie _ value) = value ∷ []\n"
NOTE = "\nabbrev note_log : List Bytes → Result → Result\nnote_log it (result (reply s w g h _) rest) = result (reply s w g h it) rest\n"
CHANGES = [
    ("session の本人を、いつも利用者 1 にする", "session fresh id ∷ [])", "session fresh 1 ∷ [])", ""),
    ("cookie の照合を、先頭が合えばよいことにする", "same [] (_ ∷ _) = false", "same [] (_ ∷ _) = true", ""),
    ("知らない cookie を、利用者 1 とみなす", "owner [] _ = nobody", "owner [] _ = user 1", ""),
    ("token を cookie に入れても通す", "who _ sessions (cookie value) = owner sessions value", "who keys sessions (cookie value) = either (owner sessions value) (holder keys value)", "\nabbrev either : Who → Who → Who\neither nobody b = b\neither (user id) _ = user id\n"),
    ("session の値を bearer に入れても通す", "who keys _ (bearer token) = holder keys token", "who keys sessions (bearer token) = either (holder keys token) (owner sessions token)", "\nabbrev either : Who → Who → Who\neither nobody b = b\neither (user id) _ = user id\n"),
    ("client が持ってきた cookie の値で session を始める（固定化）", MIX, "who keys _ (bearer_and_cookie token _) = holder keys token", "", ("logging_in _ _ (bearer_and_cookie _ _) sessions = refused 401 sessions", "logging_in keys _ (bearer_and_cookie token value) sessions = adopt (holder keys token) value sessions", "\nabbrev adopt : Who → Bytes → List Session → Result\nadopt nobody _ sessions = result (reply 401 nobody [] [] []) sessions\nadopt (user id) value sessions = result (reply 201 nobody (value ∷ []) [] []) (sessions ++ session value id ∷ [])\n")),
    ("session の値に token を使う", MADE, "result (reply 201 nobody (token ∷ []) [] []) (make_room id sessions ++ session token id ∷ [])", ""),
    ("session の値に、利用者の番号を使う", MADE, "result (reply 201 nobody ((id ∷ []) ∷ []) [] []) (make_room id sessions ++ session (id ∷ []) id ∷ [])", ""),
    ("cookie で login をやり直せる", COOKIE_LOGIN, "logging_in _ fresh (cookie value) sessions = again (owner sessions value) fresh sessions", "\nabbrev again : Who → Bytes → List Session → Result\nagain nobody _ sessions = result (reply 401 nobody [] [] []) sessions\nagain (user id) fresh sessions = result (reply 201 nobody (fresh ∷ []) [] []) (sessions ++ session fresh id ∷ [])\n"),
    ("login の値をログに書く", MADE, MADE.replace("(fresh ∷ []) [] []", "(fresh ∷ []) [] (fresh ∷ [])"), ""),
    ("login の値を本文にも書く", MADE, MADE.replace("(fresh ∷ []) [] []", "(fresh ∷ []) (fresh ∷ []) []"), ""),
    ("届いた cookie をログに書く", DISPATCH, "respond keys sessions _ (request proof _ read) = note_log (sent proof) (reading (who keys sessions proof) sessions)", SENT + NOTE),
    ("読むたびに、同じ cookie を渡し直す", DISPATCH, "respond keys sessions _ (request proof _ read) = give (sent proof) (reading (who keys sessions proof) sessions)", SENT + "\nabbrev give : List Bytes → Result → Result\ngive it (result (reply s w _ h l) rest) = result (reply s w it h l) rest\n"),
    ("読む応答に、全員の session の一覧を付ける", READ, READ.replace("(user id) [] [] []", "(user id) [] (values sessions) []"), VALUES),
    ("知らない cookie には 403", NOBODY, "reading nobody sessions = refused 403 sessions", ""),
    ("session が 1 つもないときだけ 404", NOBODY, "reading nobody [] = refused 404 []\nreading nobody (one ∷ rest) = refused 401 (one ∷ rest)", ""),
    ("2 つある cookie の最初を使う", TWO, "who _ sessions (two_cookies value _) = owner sessions value", ""),
    ("2 つある cookie の最後を使う", TWO, "who _ sessions (two_cookies _ value) = owner sessions value", ""),
    ("token と cookie の両方があるとき、cookie を使う", MIX, "who _ sessions (bearer_and_cookie _ value) = owner sessions value", ""),
    ("token と cookie の両方があるとき、token を使う", MIX, "who keys _ (bearer_and_cookie token _) = holder keys token", ""),
    ("別の site からの追加を受ける", "may_change (cookie _) from_ = is_here from_", "may_change (cookie _) _ = true", ""),
    ("`Origin` がなければ、追加を受ける", "is_here unsaid = false", "is_here unsaid = true", ""),
    ("別の site からの logout を受ける", "cond (is_here from_) (result (reply 204", "cond true (result (reply 204", ""),
    ("cookie での追加を、いつも断る", "may_change (cookie _) from_ = is_here from_", "may_change (cookie _) _ = false", ""),
    ("読むのにも `Origin` を求める", DISPATCH, "respond keys sessions _ (request proof from_ read) = adding (who keys sessions proof) proof from_ sessions", ""),
    ("login のとき、全員の session を消す", "(make_room id sessions ++", "([] ++", ""),
    ("上限を、全員の合計で数える", "(suc (count id sessions))", "(suc (count_all sessions))", "\nabbrev count_all : List Session → ℕ\ncount_all [] = 0\ncount_all (_ ∷ rest) = suc (count_all rest)\n"),
    ("いっぱいのとき、ほかの人の古い session を消す", "(drop_oldest id sessions)", "(drop_first sessions)", "\nabbrev drop_first : List Session → List Session\ndrop_first [] = []\ndrop_first (_ ∷ rest) = rest\n"),
    ("session の数に上限がない", "(make_room id sessions ++", "(sessions ++", ""),
    ("login の前に、自分の session をすべて消す", "(make_room id sessions ++", "(drop_oldest id (drop_oldest id sessions) ++", ""),
    ("login に成功と答えて、session を足さない", " ++ session fresh id ∷ [])", ")", ""),
    ("login の応答に cookie を付けない", MADE, MADE.replace("(fresh ∷ [])", "[]"), ""),
    ("logout しても session が残る", OUT, OUT.replace("(without value sessions)", "sessions"), ""),
    ("logout すると、全員の session が消える", OUT, OUT.replace("(without value sessions)", "[]"), ""),
    ("logout すると、自分のほかの session も消える", "logging_out (user _) (cookie value) from_ sessions", "logging_out (user id) (cookie value) from_ sessions", "", (OUT, OUT.replace("(without value sessions)", "(theirs id sessions)"), "\nabbrev theirs : ℕ → List Session → List Session\ntheirs _ [] = []\ntheirs id (session value other ∷ rest) = cond (eqb other id) (theirs id rest) (session value other ∷ theirs id rest)\n")),
    ("読むと session が終わる", READ, READ[:-8] + "(drop_oldest id sessions)", ""),
    ("自分の site から読んだときだけ、session が終わる", DISPATCH, "respond keys sessions _ (request proof here read) = end_one (reading (who keys sessions proof) sessions)\nrespond keys sessions _ (request proof elsewhere read) = reading (who keys sessions proof) sessions\nrespond keys sessions _ (request proof unsaid read) = reading (who keys sessions proof) sessions", "\nabbrev drop_first : List Session → List Session\ndrop_first [] = []\ndrop_first (_ ∷ rest) = rest\n\nabbrev end_one : Result → Result\nend_one (result now rest) = result now (drop_first rest)\n"),
    ("token では読めない", "who keys _ (bearer token) = holder keys token", "who _ _ (bearer _) = nobody", ""),
    ("別の site からの追加を 403 で断るが、session を消す", "(refused 403 sessions)\n\nabbrev pub respond", "(refused 403 [])\n\nabbrev pub respond", ""),
    ("403 の応答に、本人の番号を書く", "(refused 403 sessions)\n\nabbrev pub respond", "(result (reply 403 nobody [] ((id ∷ []) ∷ []) []) sessions)\n\nabbrev pub respond", ""),
    ("logout に 200 と答える", "reply 204 nobody", "reply 200 nobody", ""),
]
