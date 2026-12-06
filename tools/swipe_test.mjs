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
// --- 전문 읽기(상세) / 쌓인 통찰 ---
const fs = await import("node:fs");
const shotFull = async (name, h) => { const r = await send("Page.captureScreenshot", { format: "png", clip: { x: 0, y: 0, width: 390, height: h, scale: 1 }, captureBeyondViewport: true }); fs.writeFileSync("/workspace/invest-board-shots/" + name, Buffer.from(r.result.data, "base64")); };
const btnN = await ev("document.querySelectorAll('.read .r-btn').length");
ok("카드에 '전문 읽기' 버튼이 있음", btnN >= 11, "buttons=" + btnN);
const ptsMax = await ev("Math.max(...[...document.querySelectorAll('.r-pts li')].map(l=>l.textContent.length))");
ok("카드 짧은 정리는 한 줄이 짧음", ptsMax <= 70, "max=" + ptsMax);
await shotFull("reads_cards_390.png", 1500);
await ev("document.querySelector('.read .r-btn').click()"); await sleep(800);
const dh = await hash();
ok("버튼 → #/r/ 상세", dh.startsWith("#/r/"), dh);
const heads = await ev("[...document.querySelectorAll('.read-detail .rd-sec h3')].map(h=>h.textContent)");
console.log("상세 섹션:", JSON.stringify(heads));
ok("상세 섹션 구성", ["핵심 주장","원문 핵심 발언","쉬운 비유","반대 시각 · 한계","그래서 남는 것","용어 사전"].every((t) => heads.includes(t)));
ok("상세에 원문 보기 링크", (await ev("!!document.querySelector('.read-detail .rd-orig a[target=_blank]')")));
ok("상세 가로 넘침 없음", (await ev("document.documentElement.scrollWidth")) <= 390);
const chips = await ev("[...document.querySelectorAll('.read-detail .chip')].map(c=>c.textContent)");
console.log("연결 칩:", JSON.stringify(chips));
ok("상세 연결 칩(목표/공부)", chips.length >= 1);
await swipe(300, 500, 100, 500); ok("상세(#/r/)에서 스와이프 동작 없음", (await hash()) === dh, await hash());
await shotFull("read_detail_390.png", 4200);
await ev("history.back()"); await sleep(700);
await send("Page.navigate", { url: base + "#/t/reads" }); await sleep(1200);
await ev("document.querySelector('[data-rview=insights]').click()"); await sleep(500);
const insN = await ev("document.querySelectorAll('.ins').length");
ok("쌓인 통찰 보기", insN >= 11, "items=" + insN);
await ev("document.querySelector('[data-kind=\"에세이\"]').click()"); await sleep(400);
const insE = await ev("document.querySelectorAll('.ins').length");
ok("종류 필터(에세이) 적용", insE >= 1 && insE < insN, "essay=" + insE);
ok("통찰 보기 가로 넘침 없음", (await ev("document.documentElement.scrollWidth")) <= 390);
await ev("window.scrollTo(0,0)");
await shotFull("reads_insights_390.png", 1300);
console.log(results.every(Boolean) ? "ALL PASS" : "SOME FAIL");
ws.close(); process.exit(results.every(Boolean) ? 0 : 1);
