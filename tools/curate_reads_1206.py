"""읽을거리 큐레이션 기준 변경(2026-12-06): 뉴스 기사 제외, 통찰·흐름·트렌드 중심.
data.json 의 reads 를 다시 구성한다(멱등). 실행 전 data.json 은 tools/data_backup_pre_curate.json 으로 복사해 둠."""
import json, pathlib
p = pathlib.Path("data.json")
d = json.loads(p.read_text(encoding="utf-8"))
by = {r["url"]: r for r in d["reads"]}
U = {
 "vlsi_bc": "https://www.vlsi.kr/ko/broadcom-ai-revenue-test-ko/",
 "vlsi_gpu": "https://www.vlsi.kr/ko/gpu-rental-two-tier-ko/",
 "sa_jensen": "https://newsletter.semianalysis.com/p/no-red-flags-jensen-is-back-but-things",
 "sa_anna": "https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna",
 "epoch_dbl": "https://epoch.ai/data-insights/ai-computing-capacity-additions-doubling",
 "epoch_spend": "https://epoch.ai/data-insights/anthropic-openai-compute-spend-growth",
 "sp": "https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/11/the-now-higher-price-of-intelligence",
 "dwarkesh": "https://www.dwarkesh.com/p/no-internal-external-gap",
}
# S&P URL 은 기존 데이터의 값을 그대로 쓴다(위 추정 URL 과 다를 수 있어 앞부분으로 찾음)
sp = next(r for r in d["reads"] if r["source"].startswith("S&P Global"))
U["sp"] = sp["url"]
keep = {}
for k, u in U.items():
    keep[k] = by[u]

def upd(k, date, kind, insight):
    r = keep[k]; r["date"] = date; r["kind"] = kind; r["insight"] = insight

upd("vlsi_bc", "2026-12-06", "분석", "AI 반도체가 전체 매출 가이던스 $348억의 약 62%($217억)라서, Broadcom 실적은 사실상 'AI 칩 수요 시험'이 됐어요.")
upd("dwarkesh", "2026-12-06", "에세이", "'너무 위험해서 공개 못 한다'면서 그 모델로 다음 AI를 만들게 두는 건 모순이라는 반박이 핵심이에요.")
upd("vlsi_gpu", "2026-12-05", "분석", "'GPU 임대료 40% 폭락' 헤드라인과 달리 실제 체결 지수(B200)는 한 달 -0.5%라서, 작은 묶음 시장과 큰 학습용 시장을 나눠 봐야 해요.")
upd("sa_jensen", "2026-12-05", "분석", "중국 수출 통제의 구멍(동남아 우회, 원격 임대)이 막히기 시작하면서, 일부 AI 클라우드 계약이 이미 미뤄지거나 취소되고 있어요.")
upd("epoch_dbl", "2026-12-05", "분석", "'컴퓨팅이 부족하다'의 크기는 9개월마다 두 배예요. 성장이 느려지고는 있지만 통계적으로 확실하지는 않아요.")
upd("sa_anna", "2026-12-04", "분석", "Amazon이 자체 AI 칩을 '자기 서비스용'에서 '외부 판매용'으로 바꾸면 Nvidia와 같은 칩 장사가 돼요. 근거는 가격 대비 성능이에요.")
upd("epoch_spend", "2026-12-04", "분석", "Anthropic의 컴퓨팅 지출은 분기 약 $98.6억, 해마다 약 4배예요. 이 속도가 이어질지가 AI 인프라 수요의 핵심 질문이에요.")
upd("sp", "2026-12-04", "리포트", "AI 투자가 '번 돈'에서 '앞으로의 계약'으로 옮겨가고 있고, 그 계약의 40%가 적자인 두 회사에 쏠려 있어요.")

new = [
 dict(date="2026-12-06", published="2026-11-30", title="We Must Pace the Frontier, Part 2",
  url="https://darioamodei.com/post/we-must-pace-the-frontier-part-2", source="Dario Amodei (Anthropic CEO) 본인 에세이",
  lang="en", topic="AI 판도", kind="에세이", minutes=20,
  title_ko="우리는 AI 개발 속도를 조절해야 한다, 2부",
  summary="Anthropic CEO가 'AI가 AI를 만드는 속도'에 법적 제한을 두자며 5가지 원칙을 내놓고, 자기 회사가 이미 하고 있는 조치를 공개한 글이에요.",
  why="AI 업계의 큰 방향(속도 조절이냐 경쟁이냐)을 CEO 본인의 말로 읽을 수 있어요.",
  insight="AI 회사 CEO가 직접 'AI가 AI를 만드는 속도에 법적 제한을 걸자'고 하고, 자기 회사 다음 모델 훈련을 6주 이상 미룬 점이 새로워요.",
  ko_points=[
   "AI가 다음 세대 AI를 만드는 '자기 개선'이 업계에서 시작됐다고 보고, 법으로 속도를 조절하자는 글이에요. 개발을 멈추는 건 불가능하고 바람직하지도 않다고 해요.",
   "법에 담길 5원칙: ①새 모델 훈련·내부 사용 때마다 위험 평가 ②정부·제3자의 시험과 감사 ③직원 수준으로 접근하는 외부 평가자(은행 감독관처럼) ④AI가 AI를 만드는 속도 제한 ⑤위험한 모델의 훈련·배포 차단.",
   "속도 제한 아이디어: 훨씬 강해진 새 모델은 처음 60~90일 동안 다음 모델을 만드는 연구에 쓰지 못하게 해요. 안전·보안 연구는 예외예요.",
   "Anthropic이 이미 한 일: 새 모델을 훈련한 뒤 14일간 차기 모델 연구에 쓰지 않기, 다음 모델 사전훈련을 11월에서 1월로 최소 6주 미루기, 기술 직원 수십 명을 안전·보안 쪽으로 옮기기(100명 이상 추가 이동 중).",
   "내부 시스템의 보안 문제 1만 8천 건 이상을 찾아 고쳤다고도 밝혔어요."]),
 dict(date="2026-12-06", published="2026-12-03", title="An Interview With AWS CEO Matt Garman About AWS's Past and Future",
  url="https://stratechery.com/2026/an-interview-with-aws-ceo-matt-garman-about-awss-past-and-future/", source="Stratechery (Ben Thompson) 인터뷰",
  lang="en", topic="기업", kind="인터뷰", minutes=35,
  title_ko="AWS 대표 맷 가먼 인터뷰: AWS의 과거와 미래",
  summary="re:Invent 직전에 녹음한 AWS 대표 인터뷰예요. 자체 칩(Nitro·Graviton·Trainium) 전략, 칩을 외부에 파는 이유, AI 시대의 AWS를 이야기해요.",
  why="AWS가 Nvidia 의존을 어떻게 줄이려는지 대표의 설명으로 들을 수 있어요.",
  note="Stratechery 구독 글이라 원문 링크에서는 일부만 열릴 수 있어요",
  insight="컴퓨팅이 남아도는 세상이 와도, 직접 설계한 칩과 공급망으로 원가를 쥔 쪽이 이긴다는 게 AWS 대표의 논리예요.",
  ko_points=[
   "서버 가상화를 전용 칩(Nitro)에 넘기는 구조에서 출발해, Annapurna Labs 인수, Graviton·Trainium 칩으로 이어진 AWS의 칩 전략을 설명해요.",
   "메모리·기판 같은 부품 공급망도 처음부터 끝까지 직접 관리한다고 해요. Trainium3는 Trainium2보다 더 빠르게 늘고 있다고 말했어요.",
   "컴퓨팅이 부족하든 남아돌든 원가를 쥔 쪽이 유리하고, 남아돌면 가격 경쟁이라 오히려 더 중요해진다는 입장이에요.",
   "'PyTorch 코드 한 줄만 바꾸면 Trainium에서 돌아서 Nvidia의 CUDA 장벽이 없어졌다'고 주장해요. 회사 대표의 주장이라는 점은 감안해야 해요.",
   "서버를 외부에 파는 이유: 자체 데이터센터를 가진 국가·기업 수요가 있고, 서버는 돈을 바로 받아서 데이터센터 투자 자금에도 도움이 된다고 설명해요."]),
 dict(date="2026-12-06", published="2026-11-24", title="Situational Awareness LP, Letter 5 (Q3 2026)",
  url="https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalwareness-lpletter-5-q32026.pdf",
  source="Situational Awareness LP (Leopold Aschenbrenner) 투자자 편지", lang="en", topic="AI 판도", kind="편지", minutes=60,
  title_ko="Situational Awareness LP 5번째 투자자 편지 (2026년 3분기)",
  summary="AI에 크게 투자한 펀드의 3분기 편지예요. 7월의 큰 손실, 2027년 전망, 가장 큰 위험(정치적 속도 제한)을 직접 이야기해요. 167쪽짜리라 앞부분 요약 위주로 확인했어요.",
  why="AI 낙관론의 최전선에 있는 사람이 위험을 어떻게 보는지 알 수 있어요.",
  note="펀드가 쓴 주장·예측이고 감사받은 수치가 아니에요",
  insight="AI 낙관론의 선두 주자도 가장 큰 위험을 기술이 아니라 '정치적 속도 제한'으로 본다는 점이 눈에 띄어요. (펀드의 주장이에요)",
  ko_points=[
   "AI 전문 펀드가 11/24에 낸 투자자 편지예요. 7월에 6월 고점 대비 67%(순) 빠졌고, 그 뒤 공매도와 차입을 모두 정리했다고 밝혀요.",
   "핵심 주장: AI가 AI 연구를 가속하기 시작했고, 2027년 한 해에 2024년 속도 기준 약 3년치 진전이 온다고 예상해요.",
   "매출 예측: OpenAI·Anthropic의 연 환산 매출 합계가 2027년 말 $1조를 넘을 거래요. Anthropic은 2025년 초 $10억에서 2026년 10월 $810억(연 환산)으로 컸다고 적었어요.",
   "가장 큰 위험은 기술이 아니라 정치예요. 속도를 늦추는 '페이싱'(규제·일시 중단 포함)을 주된 시나리오로 보고, AI 개발이 완전히 멈출 가능성도 10% 정도로 적었어요.",
   "수치는 펀드가 직접 계산한 것이고, 저는 167쪽 중 요약과 몇몇 대목만 확인했어요."]),
]
reads = new[:1] + [keep["dwarkesh"]] + new[1:] + [r for k, r in keep.items() if k != "dwarkesh"]
reads.sort(key=lambda r: (-int(r["date"].replace("-", "")), 0 if r["lang"] == "ko" else 1))  # 안정 정렬: 날짜 안 순서 유지
d["reads"] = reads
p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
for r in reads: print(r["date"], r["lang"], r["kind"], "|", r["title"][:55])
