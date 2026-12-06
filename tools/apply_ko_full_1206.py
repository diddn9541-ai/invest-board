# -*- coding: utf-8 -*-
"""ko_full 콘텐츠(ko_full_1206_a/b)를 data.json 에 적용한다(멱등). 공부 노트에 새 용어도 추가."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import ko_full_1206_a as A, ko_full_1206_b as B

p = pathlib.Path("data.json")
d = json.loads(p.read_text(encoding="utf-8"))
by = {r["url"]: r for r in d["reads"]}
for k, v in {**A.K, **B.K}.items():
    r = by[v["url"]]
    r["id"] = v["id"]
    r["ko_points"] = v["ko_points"]
    r["ko_full"] = v["ko_full"]
    r["glossary"] = [{"term": t, "easy": e} for t, e in v["glossary"]]
    r["related_goals"] = v["related_goals"]
    r["related_study_terms"] = v["related_study_terms"]
missing = [r["title"] for r in d["reads"] if not r.get("id")]
assert not missing, missing

NEW_TERMS = [
 ("재귀적 자기개선(RSI)", "AI가 다음 세대 AI를 만드는 데 쓰여서, 발전이 스스로 빨라지는 고리입니다.", "Anthropic이 이 고리에 '대기 기간(60~90일)' 법을 제안했습니다. AI 속도 논쟁의 핵심 단어입니다.", "Dario 에세이·Dwarkesh 에세이"),
 ("오픈 웨이트", "AI가 학습한 숫자(가중치)를 공개해서 누구나 내려받아 돌릴 수 있게 한 모델입니다.", "Amazon이 1.1조 매개변수 모델 'Ergo'를 공개했습니다. 모델 서비스가 흔한 상품이 되는지 보는 단서입니다.", "SemiAnalysis 12/4"),
 ("감가상각 대비 설비투자", "새로 짓는 돈(capex)을 낡아 가는 몫(감가상각)으로 나눈 비율입니다. 100%면 유지, 높을수록 크게 늘리는 중입니다.", "S&P가 S&P 500의 이 비율을 206%(1980년대 이후 최고)로 전망했습니다.", "S&P Global 리서치"),
 ("잉여현금흐름(FCF)", "영업으로 번 현금에서 설비투자를 뺀 남는 돈입니다. 마이너스면 번 돈보다 더 쓴다는 뜻입니다.", "대형 클라우드 5곳의 FCF가 2026~2028년 마이너스로 예상됩니다.", "S&P Global 리서치"),
 ("수주잔고(RPO)", "고객과 계약했지만 아직 매출로 잡히지 않은 금액입니다.", "빅테크 4곳의 RPO $2.5조 중 40%가 Anthropic·OpenAI 몫입니다. Oracle 실적에서 이 숫자를 봅니다.", "S&P Global 리서치"),
 ("H100 환산(H100e)", "여러 AI 칩의 계산 능력을 Nvidia H100 몇 개 분인지로 맞춰 센 단위입니다.", "Epoch는 새로 팔리는 AI 컴퓨팅이 약 9개월마다 두 배라고 이 단위로 계산했습니다.", "Epoch AI"),
 ("커스텀 칩(ASIC·XPU)", "특정 고객의 작업에 맞춰 설계한 전용 칩입니다. 범용 GPU와 달리 한 고객과 함께 만듭니다.", "Broadcom AI 매출 $217억의 한 축이고, AWS Trainium도 이 계열입니다. 고객 한두 곳의 결정에 크게 흔들릴 수 있습니다.", "VLSI Korea·AWS 인터뷰"),
 ("오퍼 가격 vs 거래 가격", "오퍼는 제시·협상 중인 가격, 거래는 실제로 결제된 가격입니다.", "'GPU 임대료 40% 하락'은 오퍼 보도였고, B200 거래 지수는 한 달 -0.5%였습니다. 기사를 볼 때 먼저 구분합니다.", "VLSI Korea 12/4"),
 ("원격 접속 수출(BIS 규칙)", "칩을 보내는 것뿐 아니라 중국 고객이 해외 데이터센터 GPU를 원격으로 쓰는 것도 수출로 보는 미국 규칙입니다(11/19).", "중국에 약 200개 이상의 GB300급을 공급하는 곳은 2027/2/17까지 허가를 받거나 접속을 끊어야 합니다.", "SemiAnalysis 12/4"),
]
st = next(n for n in d["notes"] if n["id"] == "note-study")
have = {t["term"] for t in st["terms"]}
added = []
for term, meaning, why, src in NEW_TERMS:
    if term not in have:
        st["terms"].append({"term": term, "meaning": meaning, "why": why, "added": "12/06", "source": "읽을거리 " + src})
        added.append(term)
if added:
    st["updated"] = "2026-12-06"
    st["versions"].append({"v": st["versions"][-1]["v"] + 1, "date": "2026-12-06", "change": "읽을거리에서 용어 추가: " + ", ".join(added), "by": "읽을거리"})
p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("reads", len(d["reads"]), "ko_full", sum(1 for r in d["reads"] if r.get("ko_full")), "terms added", len(added))
