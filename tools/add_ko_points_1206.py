import json, pathlib
p = pathlib.Path("data.json")
d = json.loads(p.read_text(encoding="utf-8"))

K = {
"https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/11/the-now-higher-price-of-intelligence": dict(
 title_ko="AI의 값이 더 올랐다: 5대 클라우드의 투자 확대, 마이너스 잉여현금, 두 AI 연구소 의존",
 ko_points=[
  "대형 클라우드 5곳이 2026~2030년에 쓸 투자액 추정이 $5.8조예요. 8월 추정보다 $5천억 늘었어요.",
  "지금까지 AI 투자는 회사가 번 현금으로 해 왔는데, 이제 투자액이 영업현금흐름보다 커질 전망이에요.",
  "그래서 2026~2028년 잉여현금흐름(쓰고 남는 돈)이 마이너스로 예상돼요.",
  "Alphabet·Microsoft·Oracle·Amazon이 받아 둔 앞으로의 매출 계약이 $2.5조인데, 그중 40%가 적자인 Anthropic·OpenAI 두 곳 몫이에요.",
  "투자액이 감가상각의 206%로, 사상 최고 수준이 될 전망이에요. 차트와 상세 보고서는 확인하지 못했어요."]),
"https://stratechery.com/2026/agent-questions/": dict(
 title_ko="이번 주 Stratechery 요약: 에이전트 질문들 (2026년 49주차)",
 ko_points=[
  "한 주 동안 올라온 Stratechery 글을 소개하는 요약이에요. 링크가 걸린 글만 무료예요.",
  "AWS 연례 행사(re:Invent)는 에이전트(AI가 알아서 일하는 방식)를 어떻게 제공할지 매우 일관되게 보여 줬다고 평가해요.",
  "AWS가 새 오픈 웨이트 모델 'Ergo'를 깜짝 공개했고, 성능이 꽤 좋아 보인다고 해요.",
  "AWS 대표 맷 가먼 인터뷰: 컴퓨팅이 흔한 상품이 되더라도 AWS가 20년간 해 온 사업과 크게 다르지 않다는 논지예요.",
  "황 CEO 청문회 때문에 미국 양당이 반도체 규제 구멍을 막으려 한다는 이야기도 나와요. 유료 본문은 확인하지 못했어요."]),
"https://epoch.ai/data-insights/ai-computing-capacity-additions-doubling": dict(
 title_ko="새로 늘어나는 세계 AI 컴퓨팅 용량이 9개월마다 두 배가 되고 있다",
 ko_points=[
  "해마다 새로 팔리는 AI 칩의 컴퓨팅 능력(H100 환산)이 약 2.5배씩, 9개월마다 두 배로 늘고 있어요.",
  "2023년에는 연 약 6배 늘었는데, 그보다는 느려졌어요.",
  "분기별 추가량이 2024년 1분기 약 83만 개에서 2026년 2분기 약 633만 개(H100 환산)로 늘었어요.",
  "Nvidia가 가장 크고, Google(TPU)은 2026년 2분기에 약 161만 개로 크게 늘었어요.",
  "팔린 시점 기준이라 실제 가동은 몇 달 늦어요. 최근 둔화는 통계적으로 확실하지 않다고 해요."]),
"https://www.investing.com/news/stock-market-news/oracles-fiveyear-cds-widens-to-new-peak-bond-yield-hits-record-high-5067707": dict(
 title_ko="Oracle의 5년 CDS가 새 최고치로 벌어지고 채권 금리도 사상 최고",
 ko_points=[
  "Oracle의 5년 CDS(부도 대비 보험료)가 21.27bp 올라 사상 최고인 384.87bp가 됐어요.",
  "2031년 만기 채권 금리는 8.47%로 최고였고, 2036년·2050년 만기도 각각 8.91%·8.729%로 최고치를 찍었어요.",
  "주가는 7.8% 내려 3년여 만에 최저였어요. WSJ가 OpenAI의 4분기 매출이 내부 목표에 약 20% 못 미쳤다고 보도했기 때문이에요.",
  "OpenAI는 Oracle의 핵심 컴퓨팅 고객이에요. Oracle은 11월에 OpenAI 계약 자금은 다 마련됐다고 밝혔어요.",
  "S&P 신용등급은 BBB-로 투기등급 바로 위예요. 2분기 실적은 12월 중순에 발표해요."]),
"https://newsletter.semianalysis.com/p/no-red-flags-jensen-is-back-but-things": dict(
 title_ko="'위험 신호 없음': 젠슨은 돌아왔지만 상황은 달라졌다",
 ko_points=[
  "황 CEO가 복귀했지만 예전으로 돌아가지는 않는다는 글이에요. 미국 정부가 중국 반도체 문제에 본격적으로 나섰다고 봐요.",
  "대만이 수출했다는 서버 금액보다 중국이 수입했다는 금액이 75배 커요. 동남아를 거쳐 중국으로 간 AI 칩이 많다는 근거로, 2026년에만 최소 약 $110억어치로 추정해요.",
  "11/19 새 수출 규칙: 중국에 약 200개 이상의 GB300급을 원격으로 빌려주는 것도 수출로 봐요. 2027/2/17까지 허가를 받거나 접속을 끊어야 하고, 미국 안 데이터센터는 괜찮아요.",
  "이 글은 새 규칙 때문에 미뤄지거나 취소된 AI 클라우드 계약이 $125.8억 이상이라고 추적해요. 규칙을 법으로 못 박는 법안(RASA·MATCH)도 이어질 전망이라고 해요.",
  "앞으로의 예측은 유료 부분이라 확인하지 못했어요."]),
"https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html": dict(
 title_ko="WSJ가 OpenAI 4분기 매출 부진을 보도하자 네오클라우드·반도체주 급락",
 ko_points=[
  "WSJ 보도: OpenAI의 11월 말 연환산 매출이 약 $500억으로, 9월 말과 거의 같고 4분기 내부 목표보다 약 20% 낮아요.",
  "GPT-6.2가 조용히 나온 뒤 지출 증가세가 느려졌다고 해요. OpenAI는 2027년 상장을 준비 중이에요.",
  "금요일 하락폭: CoreWeave −12.2%, Nebius −11.5%, IREN −11.2%, Broadcom −7.8%, Nvidia −7.8%, 나스닥 −2.4%. Nvidia는 10-Q 제출을 미룰 거라는 보도도 있었어요.",
  "OpenAI 쪽 입장: 큰 흐름은 강하고, 기업용 매출 속도가 3분기에 두 배가 됐고, ChatGPT 광고가 연환산 $30억에 이르렀어요.",
  "FT는 OpenAI가 투자 목표를 $300억·가치 $1.4조 이상에서 최대 $200억·$1.25조로 낮췄다고 보도했어요."]),
"https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna": dict(
 title_ko="'만물상' Amazon이 이제 Annapurna 칩도 판다",
 ko_points=[
  "AWS 연례 행사(re:Invent) 정리 글이에요. Amazon이 자체 AI 칩을 AWS에서 빌려주는 데서 그치지 않고 외부에도 직접 팔려 해요. 앤디 재시 CEO가 내년에 Trainium3를 외부에 판다고 말했어요.",
  "Trainium3는 벤치마크(InferenceX)에서 가격 대비 성능이 Nvidia GB300보다 낫게 나왔다고 평가해요.",
  "새 칩 Trn3SR은 칩 하나에 SRAM 4GB를 넣은 '빠른 답변용' 칩이에요. Cerebras·Nvidia(Groq)와 같은 시장에 들어왔어요.",
  "Amazon이 1.1조 개 매개변수의 오픈 웨이트 모델 'Ergo'도 공개했어요.",
  "Graviton5(CPU)를 외부에 팔 기회에 대한 분석은 유료 부분이라 확인하지 못했어요."]),
"https://www.fool.com/investing/2026/12/04/micron-reports-dec-17-the-memory-cycle-number-to-watch/": dict(
 title_ko="Micron 12/17 실적: 메모리 사이클에서 봐야 할 숫자",
 ko_points=[
  "12/17 실적에서 볼 핵심은 조정 총마진이에요. 회사는 약 86.25%를 예상했고(지난 분기 87%), 이를 2027 회계연도의 '바닥'이라고 했어요.",
  "마진이 중요한 이유: 매출은 물량만 늘어도 오르지만, 마진은 메모리 가격이 버티는지를 보여 줘요.",
  "D램 평균 판매가격이 2026 회계연도 첫 9개월에 전년보다 약 140% 올랐고, 2027년 생산량의 75% 넘게는 이미 계약이 끝났어요.",
  "86.25% 이상이고 다음 분기 전망도 비슷하면 가격이 버틴다는 뜻이고, 아래면 상승세가 꺾이는 뜻일 수 있어요.",
  "다만 일회성 비용 약 $10억이 섞여 있어서, 조금 못 미쳐도 가격 때문이 아닐 수 있어요. 한 분기로 단정할 수 없다고 해요."]),
"https://www.investing.com/news/stock-market-news/openai-struggles-to-close-20-billion-fundraise-as-investor-doubts-grow-ft-reports-5057454": dict(
 title_ko="OpenAI, 투자자 의심이 커지며 $200억 투자 유치에 어려움 (FT 보도)",
 ko_points=[
  "FT 보도를 Reuters가 전한 짧은 기사예요. Reuters가 내용을 직접 확인하지는 못했다고 밝혔어요.",
  "OpenAI가 $200억 규모 투자 라운드를 마무리하느라 애를 먹고 있어요.",
  "투자자들이 OpenAI의 기업가치와 돈을 모을 능력을 점점 더 걱정하고 있어요.",
  "경쟁사 Anthropic의 큰 IPO가 기대보다 낮은 가치로 끝난 것도 OpenAI에 부담이라고 해요."],
 summary="OpenAI가 투자자들의 가치·현금 걱정 속에 $200억 규모 투자 라운드를 아직 마무리하지 못했다는 FT 보도예요. Anthropic의 IPO가 기대보다 낮은 가치로 끝난 것도 부담이라고 해요."),
"https://www.dwarkesh.com/p/no-internal-external-gap": dict(
 title_ko="Anthropic과 OpenAI는 비밀 내부 모델을 공개해야 한다",
 ko_points=[
  "Anthropic의 Dario가 'AI가 다음 AI를 만들 때 대기 기간(60~90일)을 두자'고 제안했어요.",
  "Dwarkesh는 거기에 조건을 더하자고 해요. 그 기간에 새 모델을 일반 대중에게 먼저 공개해야 한다는 거예요.",
  "이유: 지금 방식대로면 회사 내부 모델과 공개 모델의 격차가 점점 벌어질 거예요. 공개해서 써 봐야 모델이 말을 잘 듣는지 현실에서 확인할 수 있어요.",
  "한 유출 문서에 따르면 전 세계 Claude 사용량의 약 3분의 1이 Anthropic 내부 사용이에요(상반기에는 10% 미만).",
  "의원들이 강력한 모델의 공개를 막는 쪽으로 법을 만들까 걱정하고, 공개를 막는 게 오히려 더 위험하다고 주장해요."]),
"https://epoch.ai/data-insights/anthropic-openai-compute-spend-growth": dict(
 title_ko="Anthropic의 컴퓨팅 지출은 해마다 4배씩 늘어 OpenAI의 3배보다 빠르다",
 ko_points=[
  "Anthropic은 2026년 3분기에 컴퓨팅·인프라에 약 $98.6억을 썼어요(연 환산 약 $394.5억). 2023년 한 해는 $4.33억이었어요.",
  "해마다 약 4배씩 늘었어요. OpenAI는 약 3배씩이에요.",
  "OpenAI 수치는 공시가 아니라 언론 보도 기반이라 덜 정확해요.",
  "Anthropic은 2030년까지 $4,475억을 쓰기로 계약해 뒀어요. 지금 속도의 두 배쯤 더 늘어나는 수준이라 앞으로도 4배씩 늘지는 불분명해요. OpenAI는 같은 기간 약 $7,500억을 쓸 계획이에요."]),
}
by_url = {r["url"]: r for r in d["reads"]}
missing = [u for u in K if u not in by_url]
assert not missing, missing
for u, extra in K.items():
    by_url[u].update(extra)
en_wo = [r["title"] for r in d["reads"] if r["lang"] == "en" and not r.get("ko_points")]
assert not en_wo, en_wo
# 같은 날에는 한국어 글 먼저(날짜 최신순 유지, 날짜 안에서 ko → en, 기존 순서 유지)
d["reads"] = sorted(d["reads"], key=lambda r: (-int(r["date"].replace("-", "")), 0 if r["lang"] == "ko" else 1))
p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(d["reads"]), "reads;", sum(1 for r in d["reads"] if r.get("ko_points")), "with ko_points")
for r in d["reads"]: print(r["date"], r["lang"], r["source"][:18], "|", r["title"][:50])
