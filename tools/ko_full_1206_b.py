# -*- coding: utf-8 -*-
# 읽을거리 한국어 전문(ko_full) 콘텐츠 2/2 — 12/5, 12/4
K = {}

K["gpu_two_tier"] = dict(
 id="r-20261205-gpu2tier",
 url="https://www.vlsi.kr/ko/gpu-rental-two-tier-ko/",
 ko_points=[
  "'GPU 임대료 40% 하락'은 선별된 계약 오퍼 이야기예요.",
  "실제 거래 가격(B200)은 한 달 새 -0.5%로 거의 그대로예요.",
  "작은 묶음은 싸지고 큰 학습 묶음은 비싸져서 시장이 둘로 갈렸어요.",
 ],
 related_goals=["g-gpu-rent"],
 related_study_terms=["오퍼 가격 vs 거래 가격"],
 glossary=[
  ("오퍼 가격", "판매자가 내놓거나 협상 중인 '제시 가격'이에요. 실제로 거래된 게 아니에요."),
  ("거래 가격", "실제로 계약이 끝나 돈이 오간 가격이에요."),
  ("번들 계약", "GPU와 네트워크·전력·시설을 묶어 월 단위로 내는 큰 계약이에요."),
  ("B200·H200·H100", "Nvidia GPU의 세대 이름이에요. B200이 가장 최신이에요."),
  ("학습 블록", "수만 개 GPU를 한 장소에서 고속 네트워크로 묶은 대형 훈련용 묶음이에요."),
 ],
 ko_full=dict(
  one_line="'GPU 임대료 40% 폭락'은 선별된 계약 이야기이고, 실제 거래 가격은 거의 그대로예요. 시장이 '작은 묶음'과 '큰 학습용 묶음'으로 갈라졌어요.",
  background=[
   "11월 30일 The Information이 '선별된 다년 GPU 임대 계약 가격이 최근 몇 주간 30~40% 하락했다'고 보도했어요. 이 글(12월 4일)은 그 숫자가 시장 전체의 모습인지 따져 봐요.",
   "먼저 가격이 세 종류라는 걸 알아야 해요. ① 오퍼(제시 가격) ② 거래(실제 결제 가격) ③ 번들(GPU·네트워크·전력을 묶은 월 계약). 시장의 혼란은 대부분 이 셋을 섞는 데서 온다고 해요.",
  ],
  claims=[
   dict(h="오퍼와 거래는 달라요", p="오퍼 가격은 기대와 협상이 섞여 먼저, 크게 움직여요. 거래 가격은 늦게 움직이지만 실제로 돈이 오간 유일한 측정값이에요. 보도된 30~40% 하락은 특정 계약 형태(다년, 선별 구성)에 대한 오퍼 이야기였어요."),
   dict(h="거래 지수는 거의 보합이에요", p="Ornn 지수 기준 B200은 11월 29일 GPU 시간당 $9.49로 결제됐어요. 10월 31일 $9.54보다 -0.5%, 9월 말보다는 약 +18%예요. 붕괴하는 시장이 두 달 전보다 18% 비싸게 결제되지는 않는다고 해요."),
   dict(h="세대별로 달라요", p="30일 변동은 H200 +30.2%, H100 +5.6%, B200 -2.9%예요. 검증돼서 바로 쓸 수 있는 구형(Hopper)은 오르고, 아직 구축·검증 중인 최신품은 약해요. 27개 사업자 233개 구성의 11월 오퍼는 평균 +1.9%였고, 한 사업자만 B200 오퍼를 29.4% 내렸어요."),
   dict(h="갈림길은 클러스터 크기예요", p="Elon Musk는 11월 28일 X에, 약 5,000 GPU 미만 구축 가격은 내리고 큰 학습 블록 가격은 때로 급격히 오른다고 썼어요. 작은 묶음은 여러 사업자가 표준 네트워크로 공급할 수 있어 싸지고, 수만 GPU를 한 장소·한 고속망으로 묶는 건 공급자가 극소수라 비싸요."),
   dict(h="가장 큰 계약은 번들로 시간당 약 $11.46", p="월 $920M·약 11만 GPU 규모 용량(Anthropic 투자설명서 등에 나온 계약)을 글쓴이가 계산하면 GPU 시간당 약 $11.46이에요. 번들이라 스팟과 직접 비교는 못 하지만 B200 거래 지수 $9.49보다 위라서, '큰 묶음은 프리미엄'이라는 그림과 맞아요."),
  ],
  quotes=[
   dict(ko="붕괴하는 시장은 두 달 전보다 18% 높은 수준에서 결제되지 않는다."),
   dict(ko="희소성은 칩이 아니라 통합된 블록에 있다."),
   dict(ko="올바른 마음 모델은 하락 시장도 상승 시장도 아니다. 희소성의 단위가 GPU에서 통합 클러스터로 바뀐 분절 시장이다."),
  ],
  analogy="트럭 임대를 떠올려 보세요. 작은 용달차는 업체가 많아 값이 내려가요. 하지만 같은 날 같은 장소에 대형 트럭 수천 대를 한꺼번에 맞춰 줄 업체는 몇 곳뿐이라 값을 못 깎아요.",
  counter=[
   "SpaceX 소형 클러스터 스팟 인하($15~15.5 → $10~12) 이야기는 제3자 전언이고 SpaceX가 확인한 적이 없어요. 글도 '미확인'이라고 해요.",
   "글은 12월 B200 결제가 $9.00 아래로 한 달 내내 내려가면 '광범위한 하락'의 첫 거래 증거가 된다고 해요. 즉 아직 결론은 아니에요.",
   "분석 매체의 해석 글이고 투자 조언이 아니에요.",
  ],
  takeaways=[
   "'가격이 폭락했다'는 기사를 볼 때는 오퍼인지 거래인지부터 확인해요.",
   "GPU 임대 시장은 하나가 아니라 '작은 묶음'과 '큰 학습 블록' 두 개로 갈라졌어요.",
   "다음 확인점: 12월 B200 거래 가격($9.00 아래로 한 달 유지되나), H200 강세가 이어지나.",
  ],
 ),
)

K["sa_jensen"] = dict(
 id="r-20261205-jensen",
 url="https://newsletter.semianalysis.com/p/no-red-flags-jensen-is-back-but-things",
 ko_points=[
  "중국이 대만에서 수입했다는 서버 금액이 대만 수출 기록의 75배예요.",
  "11/19 새 규칙은 중국에 GPU를 원격으로 빌려주는 것도 '수출'로 봐요.",
  "그 여파로 AI 클라우드 계약 $12.58B 이상이 밀리거나 취소됐대요.",
 ],
 related_goals=["g-nvidia-probe", "g-gpu-rent"],
 related_study_terms=["원격 접속 수출(BIS 규칙)"],
 glossary=[
  ("BIS·IFR", "미국 상무부 산하 수출관리 기관(BIS)이 바로 시행하는 임시 최종 규칙(IFR)이에요."),
  ("원격 접속 수출", "칩을 보내지 않아도 중국 고객이 해외 GPU를 원격으로 쓰는 것을 수출로 보는 규칙이에요."),
  ("GB300", "Nvidia의 최신급 AI 서버 칩이에요."),
  ("RASA·MATCH", "수출통제를 법으로 굳히거나(RASA) 반도체 장비 규제를 넓히려는(MATCH) 법안 이름이에요."),
  ("원산지 vs 도착지", "중국은 '어디서 만들었나'를, 대만은 '어디로 보냈나'를 적어서 장부가 달라져요."),
 ],
 ko_full=dict(
  one_line="미국이 중국 반도체 문제를 본격적으로 막기 시작했고, 일부 AI 클라우드 계약이 벌써 밀리거나 취소되고 있다는 분석이에요.",
  background=[
   "Nvidia의 황 CEO는 11월 12일에 물러났다가 돌아왔고(글 제목의 '돌아왔다'), 12월 초 의회 청문회에 나갔어요. 그 사이 11월 19일에 미국 BIS가 '원격 접속 허점'을 막는 새 규칙(IFR)을 냈어요.",
   "SemiAnalysis는 AI 반도체·데이터센터를 숫자로 뜯어보는 분석 매체예요. 이 글의 앞부분은 읽을 수 있었고, 뒷부분의 '예측'은 유료라 미확인이에요.",
  ],
  claims=[
   dict(h="밀수는 숫자로 드러나요", p="중국이 대만에서 수입했다고 적는 서버 금액이 대만이 수출했다고 적는 금액의 75배예요. 대만에서 만든 칩을 말레이시아 등을 거쳐 보내도 중국은 '원산지(대만)'로 적기 때문이에요. 모든 차이가 AI 칩은 아니지만, 인도네시아·말레이시아분을 개수로 나눈 단가가 35만~45만 달러라 AI 칩일 가능성이 높다고 봐요. 공개 무역통계만으로도 2026년에 최소 약 $110억어치예요."),
   dict(h="업계가 먼저 움직였어요", p="Chosun Biz 보도로, Nvidia가 제조 파트너에 동남아 4개국 AI 서버 출하를 멈추라고 했고, Dell·Supermicro는 이미 주문된 서버도 못 보낸다고 고객에게 알렸다고 해요. 중국 입주사를 받은 데이터센터는 칩을 팔려 하고, 은행은 관련 대출을 멈췄대요."),
   dict(h="11/19 새 규칙 4가지", p="① 중국에 약 200개 이상의 GB300급을 파는 회사는 '원격 접속'도 수출로 봐요. 허가를 받거나 2027년 2월 17일까지 접속을 끊어야 하고, 미국 안 데이터센터는 괜찮아요.\n② 인도네시아·말레이시아·싱가포르·태국·브라질을 허가 대상 국가에 추가해요.\n③ 중국 계열 설계사가 싱가포르·말레이시아를 거쳐 TSMC·삼성에서 칩을 만드는 우회로를 막아요.\n④ 바이든 시절 'AI 확산 규칙'은 공식 폐지돼요(시행된 적은 없어요)."),
   dict(h="황 CEO의 주장 vs 글쓴이의 계산", p="황 CEO는 의회에서 '세계의 40·50·60%를 중국에 내주게 된다'고 했어요. 글쓴이는 40%가 되려면 면적이나 인구를 말하는 것 같고, 실제 중국으로 가는 AI 연산량(FLOPs)은 전 세계의 10% 미만이라고 해요. 이 글이 추적하는 AI 클라우드 계약 중 $12.58B 이상이 이미 지연·취소됐대요."),
   dict(h="다음 단계와 역설", p="규칙을 법으로 못 박는 RASA(국방수권법 NDAA에 담길 가능성)와 반도체 장비 수출통제를 넓히는 MATCH가 올 거라 봐요. 한편 중국 연구자들이 만든 오픈소스 소프트웨어가 미국 칩을 빠르게 해 주는 면이 있어서(예: DeepSeek 커널로 B300 처리량 3배), 중국 연구자를 막으면 그 소프트웨어 발전이 느려진다고 해요."),
  ],
  quotes=[
   dict(ko="기술 혁명마다 정부가 깨어나 관심을 갖는 시점이 오는데, AI는 이제 그 시점에 도달했습니다.", en="During every technological revolution there is a point where the government wakes up and starts to pay attention. For AI, we have now reached that point."),
   dict(ko="중국은 대만에서 대만이 수출했다고 밝힌 것의 75배 되는 서버 금액을 수입했다고 보고합니다.", en="China reports 75x more server value from Taiwan than Taiwan says it ships."),
   dict(ko="중국 연구자들이 미국 GPU를 쓰지 못하게 막으면, 미국 실리콘을 빠르게 만들어 주는 소프트웨어가 느려집니다.", en="cutting off Chinese researchers from accessing American GPUs slows down the software that makes American silicon fast."),
  ],
  analogy="공항 세관에 비유할게요. 두 나라가 같은 화물 장부를 쓰는데 한쪽에는 1개, 다른 쪽에는 75개로 적혀 있다면, 중간 경유지에서 화물이 늘어난 게 아니라 장부 밖으로 새고 있다는 신호예요. 새 규칙은 문(출하)과 창문(원격 접속)을 같이 잠그는 거예요.",
  counter=[
   "무역통계의 차이에는 AI 칩이 아닌 일반 서버도 섞여 있어요. 100% AI 칩 밀수는 아니고, 글도 이를 인정해요. 단가가 근거예요.",
   "황 CEO는 '미국 기술이 세계의 기반이 되는 편이 낫다'고 반대 논리를 폈어요. 글쓴이도 대체로 동의하지만 '디커플링은 우리가 원하든 말든 진행 중'이라고 봐요.",
   "글의 '미래 예측' 부분은 유료라 미확인이에요.",
  ],
  takeaways=[
   "수출 통제의 초점이 '칩 출하'에서 '원격 접속·우회 경로'로 넓어졌어요.",
   "정책 때문에 AI 클라우드 계약이 이미 일부 밀리고 있어요. 이 글이 추적한 것만 $12.58B 이상이에요.",
   "다음 확인점: 2027년 2월 17일 접속 차단 시한, RASA·MATCH 법안.",
  ],
 ),
)

K["epoch_doubling"] = dict(
 id="r-20261205-epochdbl",
 url="https://epoch.ai/data-insights/ai-computing-capacity-additions-doubling",
 ko_points=[
  "새로 팔리는 AI 칩의 계산 능력이 9개월마다 두 배로 늘고 있어요.",
  "2024년 1분기 약 83만 개에서 2026년 2분기 약 633만 개(H100 환산)가 됐어요.",
  "둔화 조짐은 있지만 통계적으로 확실하지 않아요.",
 ],
 related_goals=["g-bigtech-capex"],
 related_study_terms=["H100 환산(H100e)"],
 glossary=[
  ("H100 환산(H100e)", "여러 AI 칩의 계산 능력을 Nvidia H100 몇 개 분인지로 맞춰 센 단위예요."),
  ("신뢰구간", "추정값이 이 범위 안에 있을 가능성이 크다는 폭이에요(여기서는 90%)."),
  ("분기 추가량", "그 분기에 새로 팔린 양이에요. 지금까지 쌓인 총량(누적)과 달라요."),
  ("Rubin", "Nvidia의 다음 세대 AI 칩 이름이에요."),
  ("지수 성장", "매번 같은 배수로 늘어나는 성장이에요. 9개월마다 2배가 그 예예요."),
 ],
 ko_full=dict(
  one_line="해마다 새로 팔리는 AI 칩의 계산 능력은 약 2.5배씩, 9개월마다 두 배로 늘고 있어요.",
  background=[
   "Epoch AI는 AI 데이터를 모아 분석하는 연구소예요. 이 글(10월 29일)은 Nvidia·Google·AMD·Amazon·Huawei·Cambricon 6곳이 분기마다 판 AI 칩을 'H100 몇 개 분'으로 환산해서, 성장 속도를 계산했어요.",
   "H100은 Nvidia의 AI 칩 이름이고, 'H100 환산(H100e)'은 여러 칩을 H100 기준으로 맞춰 세는 단위예요.",
  ],
  claims=[
   dict(h="2.5배, 9.1개월", p="분기별 추가량은 2024년 1분기 약 83만 개에서 2026년 2분기 약 633만 개(H100 환산)로 늘었어요. 연 2.5배(90% 신뢰구간 2.3~2.7배)이고, 두 배가 되는 데 9.1개월(8.4~10개월) 걸려요."),
   dict(h="2023년에는 더 빨랐어요", p="ChatGPT와 GPT-4가 나온 직후인 2023년에는 연 약 6배였어요. 지금은 그보다 느리지만 여전히 빨라요."),
   dict(h="누가 팔았나", p="2026년 2분기 기준 Nvidia 약 395만, Google 약 161만(1분기 약 92만에서 급증), Amazon 약 29만, AMD 약 26만, Huawei 약 20만 개 분이에요."),
   dict(h="둔화는 아직 불확실해요", p="전년 대비 성장은 2025년 2분기 2.8배에서 2026년 2분기 2.2배로 줄었고, 분기 성장률도 약 32%에서 19%로 내려가는 흐름이에요. 하지만 통계적으로 확실하지 않아요(p=0.26). 칩 세대가 바뀌는 사이의 공백일 수도 있어요."),
   dict(h="한계도 분명해요", p="판 시점 기준이라 실제로 데이터센터에서 가동되기까지 몇 달 더 걸려요. Nvidia는 7월 분기까지 Rubin 칩 판매를 아직 매출로 잡지 않았어요. Intel·Meta 같은 작은 설계사는 빠졌고, 근거 데이터는 10개 분기뿐이에요."),
  ],
  quotes=[
   dict(ko="분기별 컴퓨팅 용량 추가량은 2024년 이후 해마다 약 2.5배씩 늘었습니다. 2023년의 약 6배에서는 내려온 수치입니다.", en="Quarterly additions of computing capacity have grown about 2.5× per year since 2024. That's down from roughly 6× in 2023"),
   dict(ko="추가 둔화의 증거가 일부 있지만 통계적으로 유의하지 않고, 세대 교체 사이의 공백일 수도 있습니다.", en="Some evidence suggests further deceleration … but it is not statistically significant and may also reflect a lull between generations."),
  ],
  analogy="매 분기 새로 짓는 아파트 단지로 생각해 보세요. 분기마다 새 단지가 전보다 훨씬 큰 규모로 올라오는 셈이에요. 다만 이 통계는 '분양한 집'이지 '입주해서 불이 켜진 집'이 아니라서, 실제 가동은 몇 달 늦어요.",
  counter=[
   "'판 칩'은 '켜진 칩'이 아니에요. 가동까지 시차가 있어요.",
   "10개 분기 데이터뿐이고 세대 교체 때 들쭉날쭉해서, 성장이 둔화됐는지는 아직 확답이 없어요.",
   "작은 설계사 칩은 빠졌지만, 글은 그 양이 적어서 결론이 바뀌지 않을 거라고 봐요.",
  ],
  takeaways=[
   "'AI 컴퓨팅이 부족하다'의 크기를 숫자로 잡으면, 새로 추가되는 용량이 약 9개월마다 2배예요.",
   "성장이 느려지는 듯 보이지만 아직 통계적으로 확실하지 않아요.",
   "Nvidia 비중이 가장 크고, 2026년 2분기에는 Google의 존재감이 눈에 띄게 커졌어요.",
  ],
 ),
)

K["annapurna"] = dict(
 id="r-20261204-annapurna",
 url="https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna",
 ko_points=[
  "Amazon이 자체 AI 칩을 외부에도 팔겠다는 흐름이에요. 내년부터래요.",
  "Trainium3가 Nvidia GB300보다 달러당 성능이 좋게 나왔다고 해요.",
  "빠른 답변용 새 칩 Trn3SR과 오픈 모델 Ergo도 나왔어요.",
 ],
 related_goals=["g-bigtech-capex"],
 related_study_terms=["오픈 웨이트", "커스텀 칩(ASIC·XPU)"],
 glossary=[
  ("Trainium·Annapurna", "Trainium은 Amazon의 AI 칩, Annapurna는 그 칩을 설계하는 Amazon 안의 조직이에요."),
  ("InferenceX", "AI 칩의 추론 성능을 공개로 비교하는 벤치마크예요."),
  ("SRAM과 HBM", "둘 다 칩 메모리예요. SRAM은 아주 빠르지만 작고, HBM은 크지만 상대적으로 느려요."),
  ("디코드", "AI가 답을 한 글자(토큰)씩 써 내려가는 단계예요."),
  ("오픈 웨이트·MoE", "학습된 숫자를 공개한 모델과, 질문마다 일부 전문가 부분만 켜서 쓰는 모델 구조예요."),
 ],
 ko_full=dict(
  one_line="Amazon이 자체 AI 칩(Trainium)을 AWS 안에서만 빌려주던 데서 벗어나 외부에도 팔려 하고, 가격 대비 성능이 근거라는 분석이에요.",
  background=[
   "SemiAnalysis(12월 4일)가 AWS re:Invent 2026을 정리한 글이에요. 일부는 유료이고, 저는 무료로 열린 부분만 읽었어요.",
   "Annapurna는 Amazon 안의 칩 설계 조직이에요. 2025년 12월 개편으로 AWS 대표가 아니라 Peter DeSantis 아래에서 Amazon CEO에게 직접 보고하고, AWS와 따로 손익을 가져요.",
  ],
  claims=[
   dict(h="Trainium3가 증명했다는 평가", p="Trainium3가 InferenceX(공개 성능 비교표)에 올라 GB300보다 달러당 성능이 높게 나왔다고 해요. 칩을 처음부터 AI 작업용으로 만든 설계 철학이 맞았다는 게 글의 평가예요."),
   dict(h="외부 판매 선언", p="Amazon CEO Andy Jassy가 3분기 실적 발표에서 Trainium3 외부 판매가 내년에 시작된다고 말했어요. 경쟁 칩 회사들이 큰 마진을 붙이고 있어서 Amazon에 기회라고 봐요."),
   dict(h="새 칩 Trn3SR", p="빠른 답변(디코드)용 SRAM 칩이에요. 패키지당 SRAM이 4GB로, 웨이퍼 크기 칩(Cerebras)을 빼면 가장 많고, Nvidia Groq 칩(500MB)의 약 8배예요. 한 랙에 128개, SRAM 512GB가 들어가요. Amazon은 1.1조 매개변수 모델 Ergo를 사용자당 초당 2,200토큰(Trn3 단독의 5배)으로 서비스했다고 발표했어요."),
   dict(h="오픈 모델 Ergo", p="Amazon이 오픈 웨이트 모델 Ergo를 공개했어요. 전체 1.1조 매개변수에, 한 번에 쓰는 부분은 550억(MoE)이에요."),
   dict(h="유료 부분은 미확인이에요", p="Graviton5(CPU)를 외부 고객에게 팔 기회에 대한 분석은 유료라 읽지 못했어요."),
  ],
  quotes=[
   dict(ko="이번 re:Invent를 앞두고 Amazon은 마침내 스스로를 증명했습니다. Trainium3는 이제 InferenceX에 올라 GB300 대비 더 나은 달러당 성능을 보여 줍니다.", en="Amazon has finally proven itself. Trainium3 is now on InferenceX and is demonstrating superior performance per dollar versus GB300."),
   dict(ko="Amazon은 이제 Cerebras, Nvidia Groq와 함께 빠른 추론 경기장에 들어왔습니다.", en="Amazon now joins Cerebras and Nvidia Groq in the fast inference arena."),
   dict(ko="베조스가 유명하게 말했듯, 당신의 마진은 나의 기회입니다.", en="your margin is my opportunity."),
  ],
  analogy="식당 주방에서 쓰려고 만든 특제 소스를 마트에도 납품하기 시작하는 거예요. 식당(AWS)에서만 쓸 때는 원가 절감이었지만, 마트에 팔면 소스 회사(Nvidia 같은 칩 회사)와 직접 경쟁하게 돼요.",
  counter=[
   "Amazon이 보인 '초당 2,200토큰'은 입력 길이나 한 번 묻기/여러 번 묻기 같은 조건이 빠져 있어요. 실제 에이전트 작업에서는 더 느릴 거라고 글이 말해요.",
   "Cerebras와의 비교도 짧은 단발 질문 기준이라, 실제 업무와는 달라요(글의 설명).",
   "외부 판매 규모와 마진 이야기는 글쓴이의 추정이에요. 유료 부분은 읽지 못했어요.",
  ],
  takeaways=[
   "AI 칩 시장에 Nvidia·Google TPU 말고 'Amazon 칩을 사 가는 길'이 열릴 수 있어요(내년 계획).",
   "경쟁 포인트는 최고 성능이 아니라 '달러당 성능(가격 대비 성능)'이에요.",
   "다음 확인점: Trainium3 외부 판매의 첫 고객과 가격이 나오는지.",
  ],
 ),
)

K["epoch_spend"] = dict(
 id="r-20261204-epochspend",
 url="https://epoch.ai/data-insights/anthropic-openai-compute-spend-growth",
 ko_points=[
  "Anthropic은 2026년 3분기에 컴퓨팅에 약 $98.6억을 썼어요.",
  "해마다 약 4배씩 늘었어요(OpenAI는 약 3배).",
  "3분기 지출의 절반쯤($50억)이 SpaceX에 갔어요.",
 ],
 related_goals=["g-anthropic-runrate", "g-openai-round"],
 related_study_terms=["ARR (연환산 매출)"],
 glossary=[
  ("연환산(annualized)", "한 분기 숫자에 4를 곱하듯, 1년 치로 환산한 값이에요."),
  ("S-1/A", "상장하려는 회사가 내는 신고서(수정본)예요. 재무 숫자가 들어 있어요."),
  ("컴퓨팅 지출", "AI를 훈련하고 돌리는 데 쓰는 서버·클라우드 비용이에요."),
  ("약정(commitment)", "앞으로 쓰기로 미리 계약해 둔 금액이에요."),
  ("클라우드 파트너", "컴퓨팅 용량을 빌려주는 Amazon·Google·Microsoft·SpaceX 같은 회사예요."),
 ],
 ko_full=dict(
  one_line="Anthropic이 컴퓨팅에 쓰는 돈은 해마다 약 4배로 늘어, 2026년 3분기에만 약 $98.6억이에요.",
  background=[
   "Epoch AI(11월 18일)가 Anthropic과 OpenAI의 컴퓨팅 지출을 모아 연환산으로 바꿔 보여 준 글이에요.",
   "Anthropic 숫자는 증권신고서(S-1/A)에 나온 값이라 정확하고, OpenAI는 언론 보도와 증언에 기대서 자료가 적고 불확실해요.",
  ],
  claims=[
   dict(h="숫자로 보면", p="Anthropic의 컴퓨팅 지출은 2023년 한 해 $4.33억, 2024년 $25.2억이었어요. 2025년 4분기 $29.5억, 2026년 1분기 $33.9억, 2분기 $55.6억, 3분기 $98.6억(연환산 약 $394.5억)으로 가팔라졌어요."),
   dict(h="속도는 연 4배", p="Anthropic은 약 4배씩, OpenAI는 약 3배씩 늘어난 것으로 보여요. OpenAI는 2026년에 컴퓨팅에 약 $500억을 쓸 거라고 사장이 5월에 증언했어요(전망치)."),
   dict(h="돈이 흘러가는 곳", p="대부분 Amazon·Google·Microsoft·SpaceX 같은 클라우드 파트너가 컴퓨팅을 빌려주는 대가예요. 올해 지출 증가의 상당 부분은 SpaceX예요. 3분기에 SpaceX에 약 $50억을 줬고, 그 분기 총지출의 약 절반이에요."),
   dict(h="앞으로는?", p="Anthropic은 2030년까지 컴퓨팅 $4,475억을 쓰기로 이미 계약했어요(S-1). 현재 속도에서 대략 한 번 더 두 배가 되는 수준이라, 앞으로도 연 4배씩 늘지는 불분명하다고 해요. 회사는 그보다 더 쓸 수도 있다고 밝혔고, OpenAI는 같은 기간 약 $7,500억을 쓸 계획이에요."),
   dict(h="한계", p="OpenAI 숫자는 공시가 아니라 언론 보도에 기대고 있어요. 또 달러를 전력(W)이나 연산량(FLOPS)으로 곧바로 바꿀 수 없어요. 칩 구성과 계약 조건, 임대 가격에 따라 달라서예요."),
  ],
  quotes=[
   dict(ko="Anthropic은 2026년 3분기에 컴퓨팅·인프라에 거의 100억 달러를 썼습니다. 연환산으로 약 400억 달러이고, 2023년의 4억 3,300만 달러에서 늘었습니다.", en="Anthropic spent nearly $10 billion on compute and infrastructure in the third quarter of 2026 … up from just $433 million in 2023."),
   dict(ko="올해 Anthropic 컴퓨팅 지출 증가의 상당 부분은 SpaceX 몫입니다.", en="Much of Anthropic's compute spend growth this year is attributable to SpaceX"),
  ],
  analogy="전기요금 고지서로 비유할게요. 처음엔 작던 고지서가 해마다 약 4배씩 불어나고 있고, 그 절반 가까이를 한 발전소(SpaceX)에 내고 있는 상황이에요. 앞으로 내기로 약속한 총액도 이 속도로 더 오르지 않더라도 이미 아주 큰 금액이에요.",
  counter=[
   "OpenAI 숫자는 언론 보도 기반이라 Anthropic과 같은 정확도로 비교하기 어려워요.",
   "$4,475억은 '약정'이에요. 실제로 쓰는 속도가 어떻게 될지는 글도 불분명하다고 해요.",
   "컴퓨팅 지출은 비용일 뿐이에요. 이 글은 매출이나 이익이 따라오는지는 다루지 않아요.",
  ],
  takeaways=[
   "AI 연구소의 가장 큰 비용은 컴퓨팅이고, Anthropic은 분기 약 $100억, 해마다 약 4배로 늘고 있어요.",
   "그 돈이 흘러가는 곳(Amazon·Google·Microsoft·SpaceX 등)이 AI 인프라 수요의 원천이에요.",
   "다음 확인점: Anthropic의 첫 실적 발표에서 컴퓨팅 지출과 매출 성장이 같이 가는지.",
  ],
 ),
)

K["sp"] = dict(
 id="r-20261204-sp",
 url="https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/11/the-now-higher-price-of-intelligence",
 ko_points=[
  "아마존·알파벳·마이크로소프트·메타·오라클의 2026~2030 투자 추정이 $5.8조예요.",
  "투자액이 번 현금보다 커져 잉여현금흐름이 마이너스로 예상돼요.",
  "앞으로의 계약 $2.5조의 40%가 적자인 두 AI 연구소 몫이에요.",
 ],
 related_goals=["g-bigtech-capex", "g-oracle-1215"],
 related_study_terms=["감가상각 대비 설비투자", "잉여현금흐름(FCF)", "수주잔고(RPO)"],
 glossary=[
  ("Hyper 5", "Amazon·Alphabet·Microsoft·Meta·Oracle, 이 글이 묶어 부르는 5대 클라우드 회사예요."),
  ("설비투자(capex)", "데이터센터·서버·칩 같은 설비를 사거나 짓는 데 쓰는 돈이에요."),
  ("잉여현금흐름(FCF)", "영업으로 번 현금에서 설비투자를 뺀 남는 돈이에요."),
  ("수주잔고(RPO)", "고객과 계약했지만 아직 매출로 잡히지 않은 금액이에요."),
  ("감가상각", "설비가 낡는 만큼 비용으로 나눠 잡는 것이에요."),
 ],
 ko_full=dict(
  one_line="AI 투자가 '번 돈'으로 하는 단계를 지나 '미래 계약'과 '빌리는 돈'에 기대는 쪽으로 옮겨 가고 있다는 S&P 리포트예요.",
  background=[
   "S&P Global Market Intelligence의 12월 리서치예요. 'Hyper 5'는 Amazon·Alphabet·Microsoft·Meta·Oracle을 말해요.",
   "저는 공개된 요약 페이지만 읽었어요. 본문 표와 차트는 미확인이에요.",
  ],
  claims=[
   dict(h="투자 강도 206%", p="S&P 500 전체의 'AI 투자 강도'(설비투자 ÷ 감가상각)가 206%로 1980년대 이후 최고가 될 전망이에요. 새로 짓는 돈이 낡아 가는 몫의 2배라는 뜻이에요."),
   dict(h="5.8조 달러", p="Hyper 5의 2026~2030년 설비투자 추정이 $5.8조예요. 8월 추정 $5.3조에서 석 달 만에 $5천억이 늘었어요."),
   dict(h="잉여현금이 마이너스로", p="투자액이 영업현금흐름보다 커져서 2026~2028년 잉여현금흐름이 마이너스로 예상돼요. 2000년대 초 광케이블 투자 때는 통신사들이 빚을 크게 냈지만, 이번에는 지금까지 영업현금으로 했는데 이제 자금 조달이 전환점에 왔다고 해요."),
   dict(h="계약이 두 회사에 쏠려 있어요", p="Alphabet·Microsoft·Oracle·Amazon이 확보한 앞으로의 매출 계약(RPO)이 $2.5조이고, 그중 40%가 적자인 Anthropic·OpenAI 두 곳 몫이에요."),
  ],
  quotes=[
   dict(ko="이번 AI 투자 사이클은 지금까지 영업 현금으로 자금을 댔습니다. 최근 증권사 추정 변화는 자금 조달이 전환점에 도달했음을 시사합니다.", en="this AI investment cycle has so far been funded with operating cash. The latest sell-side estimate changes from Visible Alpha suggest that funding has reached an inflection point."),
   dict(ko="적자를 내는 두 연구소인 Anthropic과 OpenAI가 이 수주잔고의 40%를 차지합니다.", en="Anthropic and OpenAI, two loss-making labs, account for 40% of these RPOs."),
  ],
  analogy="가계로 비유하면, 지금까지는 월급(영업현금)으로 집을 넓혀 왔는데 이제 공사비가 월급보다 커져서 대출이나 미래 수입 약속에 기대야 하는 순간이에요. 게다가 미래 수입 약속의 40%가 적자를 내는 두 거래처에서 나와요.",
  counter=[
   "증권사 추정치(Visible Alpha)를 모은 것이라, 추정이 바뀌면 숫자도 달라져요.",
   "수주잔고(RPO)는 '계약'이지 '받은 돈'이 아니에요. 계약이 그대로 지켜질지는 별개예요.",
   "저는 요약 페이지만 읽었어요. 세부 표와 차트는 미확인이에요.",
  ],
  takeaways=[
   "AI 투자의 질문이 '얼마나 쓰나'에서 '무엇으로 대나'로 바뀌고 있어요.",
   "숫자 3개: $5.8조(5년 투자), 206%(투자 ÷ 감가상각), 40%(적자 두 연구소 몫).",
   "다음 확인점: 빅테크 2027년 설비투자 가이던스와 Oracle 12월 실적의 수주잔고.",
  ],
 ),
)
