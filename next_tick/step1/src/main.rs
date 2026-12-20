/// now_millis より後の、最初の tick の境界（エポックからのミリ秒）
/// now_millis がちょうど境界なら、その次の境界です
fn next_boundary_after(now_millis: u128, tick_millis: u128) -> u128 {
    let tick_millis = tick_millis.max(1);
    now_millis - now_millis % tick_millis + tick_millis
}

/// 次の tick までの待ち時間と、その tick の時刻を決めます
///
/// timing_millis は予定していた次の tick の時刻です（前回の tick の時刻 + tick）
/// 現在時刻より後で、tick 以内に来るなら、そのまま使います
/// そうでなければ、現在時刻より後の最初の境界に合わせ直します
/// - 予定の時刻が現在時刻以下: 処理が tick より長引いた、または時計が進んだ
///   遅れた分の tick は取り戻さない（待ちなしで連続して実行しない）
/// - 予定の時刻が tick より先: 時計が戻った
///   予定の時刻まで待たない（その間、収集も古い点の削除も止まってしまう）
///
/// last_millis は直前に実行した tick の時刻です（まだ実行していなければ None）
/// 決めた時刻がそれと同じなら、その次の境界にします（同じ境界で2回実行しない）
/// - 待っている間に壁時計がわずかに遅れると、境界の少し手前で起きて実行したことになり、
///   次の周で、現在時刻より後の最初の境界が「いま実行した境界」になる
/// - 決めた時刻が直前の時刻より前なら、時計が 1 tick を超えて戻っている
///   その場合は直前の時刻に縛られず、現在時刻を基準に仕切り直す（待つのは tick 以下）
///
/// 返す待ち時間は 0 より長く、tick 以下です
/// 直前の境界を避けた場合だけ tick を超えますが、tick の2倍以下です
fn next_tick(
    now_millis: u128,
    timing_millis: u128,
    last_millis: Option<u128>,
    tick_millis: u128,
) -> (std::time::Duration, u128) {
    let tick_millis = tick_millis.max(1);
    let on_schedule = timing_millis > now_millis
        && timing_millis - now_millis <= tick_millis;
    let timing_millis = if on_schedule {
        timing_millis
    } else {
        next_boundary_after(now_millis, tick_millis)
    };
    let timing_millis = if last_millis == Some(timing_millis) {
        timing_millis + tick_millis
    } else {
        timing_millis
    };
    // 差は tick の2倍以下なので u64 に収まる（tick が極端に大きい場合だけ丸める）
    let wait_millis = u64::try_from(timing_millis - now_millis).unwrap_or(u64::MAX);

    (std::time::Duration::from_millis(wait_millis), timing_millis)
}

/// tick の時刻の進み方。次に予定している時刻と、直前に実行した時刻を持ちます
/// 時計には触りません（現在時刻は呼び出し側が渡す）
struct TickSchedule {
    tick_millis: u128,
    /// 予定している次の tick の時刻
    timing_millis: u128,
    /// 直前に実行した tick の時刻
    last_millis: Option<u128>,
}

impl TickSchedule {
    /// 最初の tick を、now_millis より後の最初の境界にします
    fn starting_at(now_millis: u128, tick: std::time::Duration) -> Self {
        let tick_millis = tick.as_millis().max(1);
        TickSchedule {
            tick_millis,
            timing_millis: next_boundary_after(now_millis, tick_millis),
            last_millis: None,
        }
    }

    /// 次に実行する tick を決め、それまでの待ち時間と、その tick の時刻を返します
    /// 呼び出し側は、待ったあとで必ずその tick を実行すること（実行したものとして覚える）
    ///
    /// 時計が飛んでいたら、tick の時刻を現在時刻に合わせ直します（next_tick）
    /// 現在時刻を取れなかった場合（None）は、予定の時刻のまま tick だけ待ちます
    fn advance(&mut self, now_millis: Option<u128>) -> (std::time::Duration, u128) {
        let (wait, timing_millis) = match now_millis {
            Some(now_millis) => next_tick(
                now_millis, self.timing_millis, self.last_millis, self.tick_millis,
            ),
            None => (
                std::time::Duration::from_millis(
                    u64::try_from(self.tick_millis).unwrap_or(u64::MAX),
                ),
                self.timing_millis,
            ),
        };
        self.last_millis = Some(timing_millis);
        // その tick が失敗しても、次の tick の時刻は進める
        // 処理が tick より長引いていたら、次の周で合わせ直す
        self.timing_millis = timing_millis + self.tick_millis;

        (wait, timing_millis)
    }
}

fn main() {
    let tick = std::time::Duration::from_millis(1000);
    let mut s = TickSchedule::starting_at(10_250, tick);
    for now in [Some(10_250), Some(11_003), Some(15_500), Some(15_999), None, Some(3_100)] {
        let (wait, at) = s.advance(now);
        println!("now={now:?} wait={wait:?} at={at}");
    }
}
