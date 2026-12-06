// 헤드리스 Chrome(CDP)에서 실제 터치 이벤트로 스와이프 동작을 검증한다.
// 사용: node tools/swipe_test.mjs <기본 URL>   (Chrome 을 --remote-debugging-port=9333 로 먼저 띄울 것)
const base = process.argv[2] || "http://localhost:8767/";
const targets = await (await fetch("http://localhost:9333/json/new?about:blank", { method: "PUT" })).json();
const ws = new WebSocket(targets.webSocketDebuggerUrl);
await new Promise((r) => (ws.onopen = r));
let id = 0; const pend = new Map();
ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && pend.has(d.id)) { pend.get(d.id)(d); pend.delete(d.id); } };
const send = (method, params = {}) => new Promise((r) => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (expr) => (await send("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true })).result.result.value;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
await send("Page.enable");
await send("Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 2, mobile: true });
await send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 5 });
async function swipe(x1, y1, x2, y2, steps = 8) {
  await send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x: x1, y: y1 }] });
  for (let i = 1; i <= steps; i++) {
    await send("Input.dispatchTouchEvent", { type: "touchMove", touchPoints: [{ x: x1 + ((x2 - x1) * i) / steps, y: y1 + ((y2 - y1) * i) / steps }] });
    await sleep(15);
  }
  await send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] });
  await sleep(400);
}
const hash = () => ev("location.hash");
const active = () => ev("(document.querySelector('.main-tabs a.on')||{}).textContent");
const results = []; const ok = (name, cond, info = "") => { results.push(cond); console.log((cond ? "PASS" : "FAIL") + " " + name + " " + info); };
await send("Page.navigate", { url: base + "#/" }); await sleep(1500);
ok("시작 탭 아침글", (await active()) === "아침글");
await swipe(300, 500, 120, 505); // 왼쪽으로 스와이프 = 다음
ok("왼쪽 스와이프 → 읽을거리", (await active()) === "읽을거리", await hash());
await swipe(300, 500, 120, 500);
ok("왼쪽 스와이프 → 종목", (await active()) === "종목", await hash());
await swipe(100, 500, 300, 500); // 오른쪽 = 이전
ok("오른쪽 스와이프 → 읽을거리", (await active()) === "읽을거리");
await swipe(100, 500, 300, 500);
ok("오른쪽 스와이프 → 아침글", (await active()) === "아침글");
await swipe(100, 500, 300, 500);
ok("첫 탭에서 오른쪽은 변화 없음", (await active()) === "아침글");
// 짧은 스와이프 / 대각선은 무시
await swipe(300, 500, 260, 500); ok("40px 스와이프 무시", (await active()) === "아침글");
await swipe(300, 400, 150, 560); ok("대각선(|dx|<1.5|dy|) 무시", (await active()) === "아침글", "dx=150,dy=160");
// 세로 스크롤은 그대로
await send("Page.navigate", { url: base + "#/t/reads" }); await sleep(1500);
const y0 = await ev("window.scrollY");
await swipe(200, 600, 205, 200, 10);
const y1 = await ev("window.scrollY");
ok("세로 스와이프는 스크롤 + 탭 유지", y1 > y0 + 50 && (await active()) === "읽을거리", `scrollY ${y0} → ${y1}`);
// 탭 줄에서 시작한 스와이프는 탭 전환 안 함
await ev("window.scrollTo(0,0)"); await sleep(200);
const tabY = await ev("(()=>{const r=document.querySelector('.main-tabs').getBoundingClientRect();return Math.round(r.top+r.height/2)})()");
await swipe(300, tabY, 100, tabY); ok("탭 줄에서 시작한 스와이프 무시", (await active()) === "읽을거리", `y=${tabY}`);
// 글 본문에서는 동작 없음
await send("Page.navigate", { url: base + "#/t/ticker" }); await sleep(1000);
const pid = await ev("(()=>{const a=document.querySelector('a[href^=\"#/p/\"]');return a?a.getAttribute('href'):''})()");
ok("글 링크 찾음", !!pid, pid);
await send("Page.navigate", { url: base + (pid || "#/p/none") }); await sleep(1200);
const h0 = await hash();
await swipe(300, 500, 100, 500);
ok("글 본문(#/p/)에서는 동작 없음", (await hash()) === h0, h0);
// 마지막 탭 쪽 + 탭 줄 자동 스크롤
await send("Page.navigate", { url: base + "#/t/goal" }); await sleep(1500);
await swipe(300, 500, 100, 500);
ok("왼쪽 스와이프 → 복기(마지막)", (await active()) === "복기", (await hash()) + " " + (await ev("(()=>{let o=[];for(let n=document.elementFromPoint(300,500);n&&n!==document.body;n=n.parentElement)o.push(n.tagName+'.'+n.className+' '+n.scrollWidth+'/'+n.clientWidth+' '+getComputedStyle(n).overflowX);return o.join(' < ')})()")));
const vis = await ev("(()=>{const n=document.querySelector('.main-tabs'),a=n.querySelector('a.on'),nb=n.getBoundingClientRect(),ab=a.getBoundingClientRect();return ab.left>=nb.left-1&&ab.right<=nb.right+1})()");
ok("활성 탭이 탭 줄 안에 보임", vis === true);
await swipe(300, 500, 100, 500); ok("마지막 탭에서 왼쪽은 변화 없음", (await active()) === "복기");
// 읽을거리 탭 소개문 확인
await send("Page.navigate", { url: base + "#/t/reads" }); await sleep(1500);
const intro = await ev("document.querySelector('.g-intro').innerText");
const sw = await ev("document.documentElement.scrollWidth");
ok("읽을거리 소개문 렌더 + 가로 넘침 없음", intro.includes("뉴스 기사가 아니라") && sw <= 390, `scrollWidth=${sw}`);
const shot = await send("Page.captureScreenshot", { format: "png", clip: { x: 0, y: 0, width: 390, height: 520, scale: 1 } });
(await import("node:fs")).writeFileSync("/workspace/invest-board-shots/reads_intro_390.png", Buffer.from(shot.result.data, "base64"));
console.log(results.every(Boolean) ? "ALL PASS" : "SOME FAIL");
ws.close(); process.exit(results.every(Boolean) ? 0 : 1);
