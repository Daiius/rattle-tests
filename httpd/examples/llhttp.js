// Node.js に入っている HTTP parser（llhttp）に、標準入力の入力を 1 つずつ読ませる。`try.py` が動かす。
// 入力の形は src/main.rt と同じ。ヘッダーを最後まで読めたら JSON を、読めなければ `-` を 1 行に書く。
// chunked の本文は最後まで読み、`end` に終わりの位置（途中なら null、形が違えば "bad"）を書く。
// `_http_common` は Node の公開された API ではないので、Node の version が変わると動かなくなることがある。
const { HTTPParser, methods } = require('_http_common');
const input = require('fs').readFileSync(0);
const parser = new HTTPParser();
let seen, flushed, whole;

function read(bytes, step) {
  parser.initialize(HTTPParser.REQUEST, {}, 1 << 20, HTTPParser.kLenientNone);
  seen = null; flushed = []; whole = false;
  parser[HTTPParser.kOnHeaders] = (more) => { flushed.push(...more); };
  parser[HTTPParser.kOnHeadersComplete] = (major, minor, headers, method, url) => {
    seen = { version: `${major}.${minor}`, method: methods[method] ?? String(method), target: url, headers: flushed.concat(headers ?? []) };
    return 0;
  };
  parser[HTTPParser.kOnMessageComplete] = () => { whole = true; };
  for (let at = 0; at < bytes.length; at += step) {
    const done = parser.execute(bytes.subarray(at, at + step));
    if (seen) return at + step;
    if (done instanceof Error) return 0;
  }
  return 0;
}

// ヘッダーのあとの、chunked の本文の終わり
function chunks(bytes, head) {
  for (let at = head; at < bytes.length && !whole; at++) {
    if (parser.execute(bytes.subarray(at, at + 1)) instanceof Error) return 'bad';
    if (whole) return at + 1;
  }
  return whole ? head : null;
}

const out = [methods.join(' ')];
for (let at = 0; at + 4 <= input.length;) {
  const size = input.readUInt32LE(at), bytes = input.subarray(at + 4, at + 4 + size);
  at += 4 + size;
  // 読めたものだけ、1 byte ずつ読み直して、ヘッダーの終わりの位置を知る
  if (!read(bytes, Math.max(size, 1))) { out.push('-'); continue; }
  const head = read(bytes, 1);
  if (!head) { out.push('- split'); continue; }
  const coded = seen.headers.some((name, i) => i % 2 === 0 && name.toLowerCase() === 'transfer-encoding');
  out.push(JSON.stringify({ head, ...seen, end: coded ? chunks(bytes, head) : head }));
}
process.stdout.write(out.join('\n') + '\n');
