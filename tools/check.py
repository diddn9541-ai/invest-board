#!/usr/bin/env python3
"""투자 게시판 배포 전 자동 검사.

회장님이 지적하신 실수는 프롬프트에 다시 적지 않고, 이 파일의 규칙으로 막습니다.
사용:
  python3 tools/check.py
  python3 tools/check.py --root /path/to/invest-board-app
  CHECK_EXPECT_UPDATED=YYYY-MM-DDTHH:MM python3 tools/check.py

하나라도 FAIL 이면 exit 1. WARN 은 기록만 하고 통과입니다.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

TAB_TYPES = {
    "ticker": "종목",
    "study": "공부",
    "calendar": "일정",
    "goal": "목표",
    "review": "복기",
}
REVIEW_IDS = {"note-journal", "note-watch", "note-scenario"}
STUDY_IDS = {"note-study"}
CALENDAR_IDS = {"note-calendar"}
GOAL_IDS = {"note-goals"}
READ_TOPICS = {"AI 판도", "네오클라우드", "반도체", "거시", "기업"}
READ_MIN_PER_DAY, READ_MAX_PER_DAY = 3, 5  # 오늘 날짜만 3~5편 필수, 지난 날짜는 1~5편(없어도 됨)
READ_KINDS = {"분석", "인터뷰", "스레드", "리포트", "편지", "에세이", "블로그"}
READ_WIRE_RE = re.compile(r"Reuters|로이터|CNBC|Bloomberg|블룸버그|연합뉴스|Yonhap|\bAP\b|뉴시스|뉴스1|Investing\.com|한국경제|한겨레|조선|중앙일보|동아|매일경제|Motley Fool", re.I)
READ_BAD_RE = re.compile(r"보유|내\s*종목|내\s*계좌|내\s*포트폴리오|주식\s*수량|계좌번호|스톡론|담보대출")
GOAL_STATUS = {"대기", "진행", "완료"}
GOAL_CATS = {"AI 업계", "네오클라우드", "거시"}
PUBLIC_FILES = ["index.html", "app.js", "styles.css", "sw.js", "manifest.json", "data.json"]

# 화면에 보이는 라벨·제목에서 금지. 본문의 '전력 연결' 같은 일반 단어는 보지 않습니다.
V_LABEL_RE = re.compile(r"(?i)(?<![A-Za-z0-9])v\d+(?![A-Za-z0-9])")
ADVICE_RE = re.compile(
    r"매수하세요|매도하세요|사세요|파세요|팔아라|사라(?![는입])|사십시오|파십시오|"
    r"지금\s*사(?:라|세요)|지금\s*팔(?:라|아라|세요)|매수 추천|매도 추천|"
    r"분할매수하세요|추매하세요|물타세요"
)
CAVEAT_RE = re.compile(r"하지만|다만|아직|그렇지만|그러나|주의|단,|확인되지|무너진 증거는 없고")
POLITE_RE = re.compile(r"(?:했|입|습|됩|싶습니다|봅니다|생각합니다)습니다|입니다|했습니다|됩니다|있습니다")
ISO_DAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ISO_MIN = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$")

# 민감정보: 기존 check_sensitive.py 를 유지하면서, 개인 보유·계좌·잔고 표현을 보강합니다.
# 회사 부채·담보 대출·희석 같은 공개 사업 사실은 걸리지 않게 합니다.
SENSITIVE_PATTERNS = [
    (r"\d[\d,]*\s*주\s*\(", "보유 주식 수"),
    (r"보유\s*\d[\d,]*\s*주", "보유 주식 수"),
    (r"\d[\d,]*\s*주\s*(보유|매입|매수)", "보유 주식 수"),
    (r"\d[\d,]*\s*만\s*원", "원화 금액(개인 대출 등)"),
    (r"키움|신한", "증권사 계좌명"),
    (r"현금\s*약?\s*\$", "현금 잔고"),
    (r"현금\s*잔고", "현금 잔고"),
    (r"순자산", "순자산"),
    (r"평단|평균\s*단가|매입\s*단가", "평단가"),
    (r"(신한|키움|개인|대통령님|회장님)[^\"]{0,20}담보|담보대출\s*[0-9]", "개인 담보대출"),
    (r"계좌번호", "계좌번호"),
    (r"개인\s*대출", "개인 대출"),
    # 사용자 개인 보유 표현 금지 (2026-12-06 회장님 지시: 공개 레포에 '내가 보유' 암시 금지)
    (r"보유\s*종목|보유종목|보유\s*\d+\s*종목|장기\s*보유|보유\s*없음|보유\s*중|내\s*종목|내\s*보유|제\s*보유|보유\s*비중|보유\s*수량|보유분", "개인 보유 표현"),
    (r"(주식|종목)\s*수량|매수\s*수량|포트폴리오\s*비중|내\s*포트폴리오|내\s*계좌", "개인 수량·계좌 표현"),
    (r"(스톡론|주식담보대출|마이너스\s*통장|신용\s*대출)", "개인 대출"),
    (r"구보규|diddn954[0-9]@|dkandlril|010-?\d{3,4}-?\d{4}|/home/box|/workspace", "개인정보·서버 경로"),
]


class Checker:
    def __init__(self, root: Path, expect_updated: str | None) -> None:
        self.root = root
        self.expect_updated = expect_updated
        self.results: list[tuple[str, str, list[str]]] = []  # name, PASS|FAIL|WARN, details
        self.data = None
        self.files: dict[str, str] = {}

    def add(self, name: str, status: str, details: list[str]) -> None:
        self.results.append((name, status, details))

    def load(self) -> list[str]:
        missing = []
        for name in PUBLIC_FILES:
            path = self.root / name
            if not path.exists():
                missing.append(f"공개 파일 없음: {name}")
                continue
            self.files[name] = path.read_text(encoding="utf-8")
        if "data.json" in self.files:
            try:
                self.data = json.loads(self.files["data.json"])
            except Exception as e:
                missing.append(f"data.json JSON 오류: {e}")
        return missing

    def known_ids(self) -> set[str]:
        d = self.data or {}
        ids = {f"morning:{i.get('date')}" for i in d.get("issues") or [] if i.get("date")}
        ids |= {n.get("id") for n in d.get("notes") or [] if n.get("id")}
        return ids

    # ----- 1. 직관적 라벨 -----
    def visible_label_strings(self) -> list[tuple[str, str]]:
        out: list[tuple[str, str]] = []
        d = self.data or {}
        meta = d.get("meta") or {}
        for key in ("title", "summary", "disclaimer"):
            if meta.get(key):
                out.append((f"meta.{key}", str(meta[key])))
        for i, issue in enumerate(d.get("issues") or []):
            loc = f"issues[{i}]({issue.get('date')})"
            for key in ("label", "title"):
                if issue.get(key):
                    out.append((f"{loc}.{key}", str(issue[key])))
            for t in issue.get("tags") or []:
                out.append((f"{loc}.tags", str(t)))
        for i, note in enumerate(d.get("notes") or []):
            loc = f"notes[{i}]({note.get('id')})"
            if note.get("title"):
                out.append((f"{loc}.title", str(note["title"])))
            for t in note.get("tags") or []:
                out.append((f"{loc}.tags", str(t)))
            for j, sec in enumerate(note.get("sections") or []):
                if isinstance(sec, dict) and sec.get("heading"):
                    out.append((f"{loc}.sections[{j}].heading", str(sec["heading"])))
        for i, t in enumerate(d.get("tickers") or []):
            loc = f"tickers[{i}]({t.get('id')})"
            for key in ("name", "holding"):
                if t.get(key):
                    out.append((f"{loc}.{key}", str(t[key])))
        # 화면 UI 문자열
        for name, text in self.files.items():
            if name in ("data.json", "sw.js", "styles.css"):
                continue
            for m in re.finditer(
                r'label:\s*"([^"]+)"|>([^<>{}]+)<|aria-label="([^"]+)"|<title>([^<]+)</title>|'
                r'apple-mobile-web-app-title"\s+content="([^"]+)"|'
                r'"(?:name|short_name|description)":\s*"([^"]+)"',
                text,
            ):
                val = next(g for g in m.groups() if g is not None).strip()
                if val:
                    out.append((f"{name}:UI", val))
        # app.js 에 하드코딩된 목록·본문 메타 문구
        app = self.files.get("app.js", "")
        for pat, what in [
            (r"마지막 업데이트", "마지막 업데이트"),
            (r"작성", "작성"),
            (r"업데이트 ·", "업데이트 ·"),
            (r"수정 기록", "수정 기록"),
            (r"같이 보면 좋은 글", "같이 보면 좋은 글"),
        ]:
            if re.search(pat, app):
                out.append(("app.js:UI", what))
        return out

    def check_labels(self) -> None:
        details = []
        for loc, text in self.visible_label_strings():
            if "연결" in text:
                # 제목·라벨·태그·탭·헤딩처럼 짧은 표시 문구만 금지. 긴 본문이 섞여 들어온 경우는 넘어갑니다.
                if len(text) <= 40 or loc.endswith((".title", ".label", ".tags", ".heading", ".name", "meta.title")) or loc.endswith(":UI"):
                    details.append(f"{loc}: 화면에 '연결'이 보입니다 — {text!r}")
            if V_LABEL_RE.search(text):
                details.append(f"{loc}: 버전식 라벨(v숫자)이 보입니다 — {text!r}")
        # app.js 탭 라벨이 직관적인 한글인지
        app = self.files.get("app.js", "")
        expected = [("morning", "아침글"), ("reads", "읽을거리"), ("ticker", "종목"), ("study", "공부"), ("calendar", "일정"), ("goal", "목표"), ("review", "복기")]
        for tid, label in expected:
            if not re.search(rf'id:\s*"{tid}"\s*,\s*label:\s*"{label}"', app):
                details.append(f"app.js 탭 '{tid}' 의 라벨이 '{label}' 이 아닙니다")
        self.add("labels_intuitive", "FAIL" if details else "PASS", details)

    # ----- 2. 탭은 종류별로 -----
    def check_tabs(self) -> None:
        details = []
        d = self.data or {}
        notes = d.get("notes") or []
        issues = d.get("issues") or []
        seen_ids: dict[str, str] = {}
        kinds_by_tab: dict[str, list[str]] = {k: [] for k in list(TAB_TYPES) + ["morning"]}

        for i, issue in enumerate(issues):
            date = issue.get("date")
            if not date:
                details.append(f"issues[{i}]: date 가 없습니다")
                continue
            eid = f"morning:{date}"
            if eid in seen_ids:
                details.append(f"같은 글이 두 번 있습니다: {eid}")
            seen_ids[eid] = "morning"
            kinds_by_tab["morning"].append(eid)
            if issue.get("type") and issue.get("type") not in (None, "morning"):
                details.append(f"{eid}: 아침글인데 type={issue.get('type')!r} 입니다")

        for i, note in enumerate(notes):
            nid = note.get("id") or f"notes[{i}]"
            typ = note.get("type")
            if typ not in TAB_TYPES:
                details.append(f"{nid}: type 이 {typ!r} 입니다. ticker/study/calendar/goal/review 중 하나여야 합니다")
                continue
            if nid in seen_ids:
                details.append(f"같은 글이 두 탭에 있습니다: {nid} ({seen_ids[nid]} 와 {typ})")
            seen_ids[nid] = typ
            kinds_by_tab[typ].append(nid)
            if nid in REVIEW_IDS and typ != "review":
                details.append(f"{nid}: 복기 노트인데 type={typ}")
            if nid in STUDY_IDS and typ != "study":
                details.append(f"{nid}: 공부 노트인데 type={typ}")
            if nid in CALENDAR_IDS and typ != "calendar":
                details.append(f"{nid}: 일정 노트인데 type={typ}")
            if nid in GOAL_IDS and typ != "goal":
                details.append(f"{nid}: 목표 노트인데 type={typ}")
            if typ == "goal" and nid not in GOAL_IDS:
                details.append(f"{nid}: type=goal 인데 목표 노트 id 가 아닙니다 (note-goals)")
            if typ == "review" and nid not in REVIEW_IDS:
                details.append(f"{nid}: type=review 인데 복기 노트 id 가 아닙니다 (note-journal/note-watch/note-scenario)")
            if typ == "ticker" and (not str(nid).startswith("note-") or nid in REVIEW_IDS | STUDY_IDS | CALENDAR_IDS | GOAL_IDS):
                details.append(f"{nid}: type=ticker 인데 종목 노트 id 가 아닙니다")

        for req in sorted(REVIEW_IDS | STUDY_IDS | CALENDAR_IDS | GOAL_IDS):
            if req not in seen_ids:
                details.append(f"필수 노트가 없습니다: {req}")

        app = self.files.get("app.js", "")
        if "e.kind === tab" not in app and "e.kind===tab" not in app:
            details.append("app.js 가 탭을 kind 로 거르지 않습니다. 글이 섞일 수 있습니다")

        self.add("tabs_by_type", "FAIL" if details else "PASS", details)

    # ----- 3. 날짜·수정 기록 -----
    def check_dates(self) -> None:
        details = []
        d = self.data or {}
        meta = d.get("meta") or {}
        updated = meta.get("updated")
        if not updated:
            details.append("meta.updated 가 없습니다")
        elif not ISO_MIN.match(str(updated)):
            details.append(f"meta.updated 형식은 YYYY-MM-DDTHH:MM (KST) 이어야 합니다: {updated!r}")
        if self.expect_updated:
            if str(updated) != self.expect_updated:
                details.append(
                    f"meta.updated 가 이번 배포 시각이 아닙니다: {updated!r} (기대 {self.expect_updated})"
                )

        for i, issue in enumerate(d.get("issues") or []):
            date = issue.get("date")
            if not ISO_DAY.match(str(date or "")):
                details.append(f"issues[{i}]: 아침글 날짜가 YYYY-MM-DD 가 아닙니다: {date!r}")

        dates = [i.get("date") for i in d.get("issues") or []]
        if dates != sorted((x for x in dates if x), reverse=True):
            details.append("issues 가 최신순(내림차순)이 아닙니다. 새 글은 맨 앞에 추가하세요")
        if len(dates) != len(set(dates)):
            details.append("issues 날짜가 중복됩니다")

        for note in d.get("notes") or []:
            nid = note.get("id")
            u = note.get("updated")
            if not ISO_DAY.match(str(u or "")):
                details.append(f"{nid}: updated 가 YYYY-MM-DD 가 아닙니다: {u!r} (목록의 MM.DD 작성/업데이트에 필요합니다)")
            versions = note.get("versions")
            if not isinstance(versions, list):
                details.append(f"{nid}: versions 배열이 없습니다")
                continue
            for j, v in enumerate(versions):
                vd = (v or {}).get("date")
                if not ISO_DAY.match(str(vd or "")):
                    details.append(f"{nid}.versions[{j}]: date 가 YYYY-MM-DD 가 아닙니다: {vd!r}")
                if not str((v or {}).get("change") or "").strip():
                    details.append(f"{nid}.versions[{j}]: 수정 기록 change 가 비어 있습니다")

        app = self.files.get("app.js", "")
        if "업데이트 · " not in app or " 작성" not in app:
            details.append("app.js 목록 라벨이 'MM.DD 업데이트 · N번 수정' / 'MM.DD 작성' 형식이 아닙니다")
        if "마지막 업데이트" not in app:
            details.append("app.js 에 '마지막 업데이트' 문구가 없습니다")
        # 수정 기록은 화면에서 최신 날짜가 위로 오게 정렬해야 합니다. data.json 저장 순서는 오름차순이어도 됩니다.
        if "수정 기록" not in app:
            details.append("app.js 에 '수정 기록' 섹션이 없습니다")
        elif "if (da < db) return 1" not in app:
            details.append("app.js 수정 기록이 최신순으로 정렬되지 않습니다")

        self.add("dates_and_history", "FAIL" if details else "PASS", details)

    # ----- 4. 아침글 하멜른 문체 -----
    def morning_units(self, issue: dict) -> list[str]:
        if issue.get("paras"):
            return [str(p) for p in issue["paras"] if str(p).strip()]
        units = []
        if issue.get("headline"):
            units.append(str(issue["headline"]))
        for x in issue.get("decisions") or []:
            units.append(f"{x.get('title','')} {x.get('detail','')}".strip())
        for x in issue.get("watch") or []:
            units.append(f"{x.get('title','')} {x.get('detail','')}".strip())
        for x in issue.get("changed") or []:
            units.append(str(x))
        return [u for u in units if u]

    def check_morning_style(self) -> None:
        details = []
        warns = []
        issues = (self.data or {}).get("issues") or []
        if not issues:
            details.append("아침글(issues)이 없습니다")
            self.add("morning_style", "FAIL", details)
            return
        for i, issue in enumerate(issues):
            date = issue.get("date") or f"issues[{i}]"
            units = self.morning_units(issue)
            n = len(units)
            blob = "\n".join(units)
            problems = []
            if n < 8 or n > 12:
                problems.append(f"번호 문단이 {n}개입니다. 8~12개여야 합니다")
            if blob and not POLITE_RE.search(blob):
                problems.append("~했습니다/~입니다 말투가 거의 보이지 않습니다")
            if blob and not CAVEAT_RE.search(blob):
                problems.append("주의·유보 문단(하지만/다만/아직 등)이 없습니다")
            # 한 줄 결론: title 이 한 문장이거나, 마지막(또는 headline) 문단이 짧은 결론
            title = str(issue.get("title") or "").strip()
            headline = str(issue.get("headline") or "").strip()
            last = units[-1] if units else ""
            title_sentences = [s for s in re.split(r"(?<=[.!?다요임])\s+", title) if s]
            conclusion_ok = False
            if title and len(title_sentences) <= 1 and len(title) <= 80:
                conclusion_ok = True
            first_head = re.split(r"(?<=[.!?다요임])\s+", headline)[0] if headline else ""
            if first_head and len(first_head) <= 80:
                conclusion_ok = True
            last_sentences = [s for s in re.split(r"(?<=[.!?다요임])\s+", last) if s]
            if last and len(last_sentences) <= 2 and len(last) <= 120:
                conclusion_ok = True
            if not conclusion_ok:
                problems.append("한 줄 결론(제목 또는 마지막 문단)이 없습니다")
            if problems:
                msg = f"{date}: " + "; ".join(problems)
                # 최신 아침글은 FAIL, 이전 글은 이미 올라간 기록이므로 WARN
                if i == 0:
                    details.append(msg)
                else:
                    warns.append(msg)
        status = "FAIL" if details else "PASS"
        self.add("morning_style", status, details + [f"WARN {w}" for w in warns])

    # ----- 5. 민감정보 + 관찰 목록 권유 금지 -----
    def check_privacy(self) -> None:
        details = []
        required = ["meta", "issues", "tickers", "study", "calendar", "bots", "org", "notes"]
        d = self.data or {}
        for k in required:
            if k not in d:
                details.append(f"data.json 최상위 키 '{k}' 없음")
        for name in PUBLIC_FILES:
            text = self.files.get(name)
            if text is None:
                continue
            for pat, label in SENSITIVE_PATTERNS:
                for m in re.finditer(pat, text):
                    line = text[: m.start()].count("\n") + 1
                    details.append(f"{name}:{line} [{label}] {m.group(0)}")
        self.add("privacy_sensitive", "FAIL" if details else "PASS", details)

    def check_watch_advice(self) -> None:
        details = []
        for note in (self.data or {}).get("notes") or []:
            if note.get("id") != "note-watch" and note.get("type") != "review":
                continue
            if not note.get("watchlist"):
                continue
            for i, item in enumerate(note.get("watchlist") or []):
                blob = " ".join(str(item.get(k) or "") for k in ("condition", "latest", "reached"))
                found = ADVICE_RE.findall(blob)
                if found:
                    details.append(
                        f"{note.get('id')} watchlist[{i}] 에 매수·매도 권유 문구가 있습니다: {found} / {item.get('condition')}"
                    )
        self.add("watchlist_no_advice", "FAIL" if details else "PASS", details)

    # ----- 5b. 목표(할 일) 노트 -----
    def check_goals(self) -> None:
        details = []
        notes = [n for n in (self.data or {}).get("notes") or [] if n.get("type") == "goal"]
        if not notes:
            details.append("type=goal 노트가 없습니다")
        seen: set[str] = set()
        today = None
        for n in notes:
            goals = n.get("goals")
            if not isinstance(goals, list) or not goals:
                details.append(f"{n.get('id')}: goals 배열이 비어 있습니다")
                continue
            for i, g in enumerate(goals):
                gid = str(g.get("id") or f"goals[{i}]")
                if gid in seen:
                    details.append(f"{gid}: 목표 id 가 중복됩니다")
                seen.add(gid)
                for key in ("title", "category", "due", "due_label", "why", "good", "bad"):
                    if not str(g.get(key) or "").strip():
                        details.append(f"{gid}: '{key}' 가 비어 있습니다")
                if g.get("category") not in GOAL_CATS:
                    details.append(f"{gid}: category 는 {sorted(GOAL_CATS)} 중 하나여야 합니다: {g.get('category')!r}")
                if g.get("status") not in GOAL_STATUS:
                    details.append(f"{gid}: status 는 대기/진행/완료 중 하나여야 합니다: {g.get('status')!r}")
                if not ISO_DAY.match(str(g.get("due") or "")):
                    details.append(f"{gid}: due 가 YYYY-MM-DD 가 아닙니다: {g.get('due')!r}")
                if not isinstance(g.get("confirmed"), bool):
                    details.append(f"{gid}: confirmed 는 true/false 여야 합니다")
                elif g["confirmed"] is False and "미확정" not in str(g.get("due_label") or ""):
                    details.append(f"{gid}: 날짜가 확정되지 않았는데 due_label 에 '미확정' 표시가 없습니다")
                if g.get("status") == "완료" and not str(g.get("result") or "").strip():
                    details.append(f"{gid}: 완료 항목인데 result 가 비어 있습니다")
                url = str((g.get("source") or {}).get("url") or "")
                if not url.startswith("https://") or not str((g.get("source") or {}).get("label") or "").strip():
                    details.append(f"{gid}: source 에 label 과 https 주소가 필요합니다")
                blob = " ".join(str(g.get(k) or "") for k in ("title", "why", "good", "bad", "result", "due_label"))
                found = ADVICE_RE.findall(blob)
                if found:
                    details.append(f"{gid}: 매수·매도 권유 문구가 있습니다: {found}")
        app = self.files.get("app.js", "")
        if "goalTabHtml" not in app or "daysUntil" not in app:
            details.append("app.js 에 목표 탭 렌더러(goalTabHtml/daysUntil)가 없습니다")
        self.add("goals_checklist", "FAIL" if details else "PASS", details)

    # ----- 5c. 읽을거리(reads) -----
    def check_ko_full(self, kf, g, loc, goal_ids, study_terms):
        """ko_full(한국어 전문 해설) 구조 검증. 문제 문자열 목록을 돌려준다."""
        out = []
        if not isinstance(kf, dict):
            return [f"{loc}: ko_full 은 객체여야 합니다"]
        def strs(key, lo, hi, maxlen=900):
            v = kf.get(key)
            if not isinstance(v, list) or not (lo <= len(v) <= hi) or not all(isinstance(t, str) and t.strip() for t in v):
                out.append(f"{loc}: ko_full.{key} 는 비어 있지 않은 문자열 {lo}~{hi}개여야 합니다")
            else:
                for t in v:
                    if len(t) > maxlen:
                        out.append(f"{loc}: ko_full.{key} 한 항목이 너무 깁니다({maxlen}자 이내)")
        if not str(kf.get("one_line") or "").strip():
            out.append(f"{loc}: ko_full.one_line(한 줄 요약)이 필요합니다")
        strs("background", 1, 3)
        strs("counter", 1, 4)
        strs("takeaways", 2, 4, 220)
        if not str(kf.get("analogy") or "").strip():
            out.append(f"{loc}: ko_full.analogy(쉬운 비유)가 필요합니다")
        cl = kf.get("claims")
        if not isinstance(cl, list) or not (3 <= len(cl) <= 6) or not all(isinstance(c, dict) and str(c.get("h") or "").strip() and str(c.get("p") or "").strip() for c in cl):
            out.append(f"{loc}: ko_full.claims 는 {{h,p}} 3~6개여야 합니다")
        qs = kf.get("quotes")
        if not isinstance(qs, list) or not (2 <= len(qs) <= 4) or not all(isinstance(q, dict) and str(q.get("ko") or "").strip() for q in qs):
            out.append(f"{loc}: ko_full.quotes 는 {{ko, en(선택)}} 2~4개여야 합니다")
        else:
            for q in qs:
                if g.get("lang") == "en" and not str(q.get("en") or "").strip():
                    out.append(f"{loc}: 영어 글의 quotes 에는 짧은 영어 원문(en)을 함께 적어야 합니다")
                    break
        gl = g.get("glossary")
        if not isinstance(gl, list) or len(gl) < 2 or not all(isinstance(t, dict) and str(t.get("term") or "").strip() and str(t.get("easy") or "").strip() for t in gl):
            out.append(f"{loc}: glossary 는 {{term, easy}} 2개 이상이어야 합니다")
        total = len(json.dumps(kf, ensure_ascii=False))
        if total < 1400:
            out.append(f"{loc}: ko_full 이 너무 짧습니다(한국어 약 1,000자 이상 필요, 현재 JSON {total}자)")
        for gid in g.get("related_goals") or []:
            if gid not in goal_ids:
                out.append(f"{loc}: related_goals 의 목표 id 를 찾을 수 없습니다: {gid}")
        for t in g.get("related_study_terms") or []:
            if t not in study_terms:
                out.append(f"{loc}: related_study_terms 의 용어가 공부 노트에 없습니다: {t}")
        return out

    def check_reads(self) -> None:
        details: list[str] = []
        warns: list[str] = []
        d = self.data or {}
        reads = d.get("reads")
        updated = str((d.get("meta") or {}).get("updated") or "")[:10]
        if reads is None:
            self.add("reads_valid", "FAIL", ["data.json 에 reads 배열이 없습니다 (오늘의 읽을거리 3~5편 필요)"])
            return
        if not isinstance(reads, list):
            self.add("reads_valid", "FAIL", ["reads 는 배열이어야 합니다"])
            return
        per_day: dict[str, int] = {}
        urls: set[str] = set()
        ids_seen: set[str] = set()
        goal_ids = {gg.get("id") for n in (d.get("notes") or []) if n.get("type") == "goal" for gg in (n.get("goals") or [])}
        study_terms = {t.get("term") for n in (d.get("notes") or []) if n.get("id") == "note-study" for t in (n.get("terms") or [])}
        for i, g in enumerate(reads):
            loc = f"reads[{i}]"
            if not isinstance(g, dict):
                details.append(f"{loc}: 객체가 아닙니다")
                continue
            for key in ("date", "published", "title", "url", "source", "lang", "topic", "summary", "why"):
                if not str(g.get(key) or "").strip():
                    details.append(f"{loc}: '{key}' 가 비어 있습니다")
            date, pub = str(g.get("date") or ""), str(g.get("published") or "")
            if date and not ISO_DAY.match(date):
                details.append(f"{loc}: date 가 YYYY-MM-DD 가 아닙니다: {date!r}")
            if pub and not ISO_DAY.match(pub):
                details.append(f"{loc}: published 가 YYYY-MM-DD 가 아닙니다: {pub!r}")
            if ISO_DAY.match(date) and ISO_DAY.match(pub) and pub > date:
                details.append(f"{loc}: 글 날짜({pub})가 노출일({date})보다 뒤입니다 — 아직 나오지 않은 글일 수 있습니다")
            if ISO_DAY.match(date) and updated and date > updated:
                details.append(f"{loc}: 노출일({date})이 meta.updated({updated}) 보다 미래입니다")
            if ISO_DAY.match(date) and ISO_DAY.match(pub) and date >= pub:
                age = (int(date[:4]) * 372 + int(date[5:7]) * 31 + int(date[8:])) - (int(pub[:4]) * 372 + int(pub[5:7]) * 31 + int(pub[8:]))
                if age > 31 * 2:
                    warns.append(f"{loc}: 글 날짜가 두 달 넘게 지났습니다 ({pub})")
            url = str(g.get("url") or "")
            if not re.match(r"^https://[^/\s]+\.[^/\s]+", url):
                details.append(f"{loc}: url 은 https 주소여야 합니다: {url!r}")
            if url in urls:
                details.append(f"{loc}: url 이 중복됩니다: {url}")
            urls.add(url)
            if g.get("lang") not in ("ko", "en"):
                details.append(f"{loc}: lang 은 ko 또는 en 이어야 합니다: {g.get('lang')!r}")
            if g.get("topic") not in READ_TOPICS:
                details.append(f"{loc}: topic 은 {sorted(READ_TOPICS)} 중 하나여야 합니다: {g.get('topic')!r}")
            if "minutes" in g and not (isinstance(g["minutes"], int) and 1 <= g["minutes"] <= 90):
                details.append(f"{loc}: minutes 는 1~90 정수여야 합니다: {g.get('minutes')!r}")
            if g.get("kind") not in READ_KINDS:
                details.append(f"{loc}: kind 는 {sorted(READ_KINDS)} 중 하나여야 합니다(단순 뉴스 기사는 읽을거리에 넣지 않습니다): {g.get('kind')!r}")
            ins = str(g.get("insight") or "").strip()
            if not ins:
                details.append(f"{loc}: insight(핵심 통찰 한 줄)가 필요합니다")
            elif len(ins) > 160:
                details.append(f"{loc}: insight 가 너무 깁니다 (160자 이내)")
            if READ_WIRE_RE.search(str(g.get("source") or "")):
                details.append(f"{loc}: 뉴스·통신사 출처는 읽을거리에 넣지 않습니다: {g.get('source')!r}")
            kp = g.get("ko_points")
            if g.get("lang") == "en":
                if not str(g.get("title_ko") or "").strip():
                    details.append(f"{loc}: 영어 글에는 title_ko(한국어 제목)가 필요합니다")
                if not isinstance(kp, list) or not (3 <= len(kp) <= 5):
                    details.append(f"{loc}: 영어 글에는 ko_points(쉬운 한국어 3~5줄)가 필요합니다")
            if kp is not None:
                if not isinstance(kp, list) or not (3 <= len(kp) <= 5) or not all(isinstance(t, str) and t.strip() for t in kp):
                    details.append(f"{loc}: ko_points 는 비어 있지 않은 문자열 3~5개여야 합니다")
                else:
                    for j, t in enumerate(kp):
                        if len(t) > 110:
                            details.append(f"{loc}: ko_points[{j}] 가 너무 깁니다 (110자 이내, 짧고 쉽게)")
                        if not re.search(r"[가-힣]", t):
                            details.append(f"{loc}: ko_points[{j}] 가 한국어가 아닙니다")
            rid = str(g.get("id") or "")
            if not re.match(r"^r-[0-9a-z-]+$", rid):
                details.append(f"{loc}: id 가 필요합니다(r-날짜-짧은이름, 소문자·숫자·-): {rid!r}")
            elif rid in ids_seen:
                details.append(f"{loc}: id 가 중복입니다: {rid}")
            ids_seen.add(rid)
            kf = g.get("ko_full")
            is_today = date == updated
            if g.get("lang") == "en" and is_today and not kf:
                details.append(f"{loc}: 오늘 날짜의 영어 글에는 ko_full(한국어 전문 해설)이 필요합니다")
            if kf is not None:
                for m in self.check_ko_full(kf, g, loc, goal_ids, study_terms):
                    details.append(m)
                kb = json.dumps(kf, ensure_ascii=False) + " " + json.dumps(g.get("glossary") or [], ensure_ascii=False)
                for pat, label in ((READ_BAD_RE, "소유·개인금융 표현"), (ADVICE_RE, "매수·매도 권유")):
                    found = pat.findall(kb)
                    if found:
                        details.append(f"{loc}: ko_full 에 {label} 이 있습니다: {sorted(set(found))}")
            elif g.get("lang") == "en" and is_today:
                pass
            if len(str(g.get("summary") or "")) > 330:
                details.append(f"{loc}: summary 가 너무 깁니다 (330자 이내, 쉬운 1~2문장)")
            if len(str(g.get("why") or "")) > 140:
                details.append(f"{loc}: why 가 너무 깁니다 (140자 이내, 1줄)")
            blob = " ".join([str(g.get(k) or "") for k in ("title", "title_ko", "summary", "why", "note", "source", "insight")] + [str(t) for t in (g.get("ko_points") or [])])
            for pat, label in ((READ_BAD_RE, "소유·개인 금융 표현"), (ADVICE_RE, "매수·매도 권유")):
                found = pat.findall(blob)
                if found:
                    details.append(f"{loc}: {label} 이 있습니다: {found}")
            per_day[date] = per_day.get(date, 0) + 1
        by_day: dict[str, list[str]] = {}
        for g in reads:
            if isinstance(g, dict):
                by_day.setdefault(str(g.get("date")), []).append(str(g.get("lang")))
        for day, langs in sorted(by_day.items()):
            if "en" in langs and "ko" in langs and langs.index("en") < len(langs) - 1 - langs[::-1].index("ko"):
                warns.append(f"{day}: 같은 날에는 한국어 글을 영어 글보다 먼저 두세요")
            if langs and "ko" not in langs:
                warns.append(f"{day}: 한국어 글이 하나도 없습니다 (영어를 못 읽으니 한국어 글을 우선하세요)")
        for day, n in sorted(per_day.items()):
            lo = READ_MIN_PER_DAY if day == updated else 1
            if not (lo <= n <= READ_MAX_PER_DAY):
                details.append(f"{day}: 읽을거리는 {lo}~{READ_MAX_PER_DAY}편이어야 합니다 (현재 {n}편)")
        if updated and not per_day.get(updated):
            details.append(f"오늘({updated}) 읽을거리가 없습니다. 3~5편을 추가하세요")
        app = self.files.get("app.js", "")
        if "readsTabHtml" not in app or "readsForDayHtml" not in app or "ko_points" not in app or "readDetailHtml" not in app or "insightsViewHtml" not in app:
            details.append("app.js 에 읽을거리 렌더러(readsTabHtml/readsForDayHtml/readDetailHtml/insightsViewHtml)가 없습니다")
        if os.environ.get("CHECK_URLS") == "1":
            import urllib.error
            import urllib.request
            for i, g in enumerate(reads):
                url = str(g.get("url") or "")
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) Chrome/120 Safari/537.36"})
                    urllib.request.urlopen(req, timeout=20).close()
                except urllib.error.HTTPError as e:
                    if e.code in (404, 410):
                        details.append(f"reads[{i}]: 링크가 {e.code} 입니다: {url}")
                    else:
                        warns.append(f"reads[{i}]: 링크 응답 {e.code} (봇 차단일 수 있음, 브라우저로 확인): {url}")
                except Exception as e:  # noqa: BLE001
                    warns.append(f"reads[{i}]: 링크 확인 실패 {type(e).__name__}: {url}")
        self.add("reads_valid", "FAIL" if details else "PASS", details + [f"WARN {w}" for w in warns])

    # ----- 6. 같이 보면 좋은 글 -----
    def check_related(self) -> None:
        details = []
        known = self.known_ids()
        for issue in (self.data or {}).get("issues") or []:
            src = f"morning:{issue.get('date')}"
            for r in issue.get("related") or []:
                if r not in known:
                    details.append(f"{src} 의 같이 보면 좋은 글 '{r}' 을 찾을 수 없습니다")
        for note in (self.data or {}).get("notes") or []:
            src = note.get("id")
            for r in note.get("related") or []:
                if r not in known:
                    details.append(f"{src} 의 같이 보면 좋은 글 '{r}' 을 찾을 수 없습니다")
        self.add("related_links", "FAIL" if details else "PASS", details)

    # ----- 7. 서비스워커 캐시 -----
    def check_sw_cache(self) -> None:
        details = []
        sw = self.files.get("sw.js", "")
        m = re.search(r'const VERSION = "([^"]+)"', sw)
        if not m:
            details.append("sw.js 에 const VERSION = \"...\" 이 없습니다")
            self.add("sw_cache_version", "FAIL", details)
            return
        version = m.group(1)
        updated = str(((self.data or {}).get("meta") or {}).get("updated") or "")
        expect_v = "v" + re.sub(r"[-T:]", "", updated) if ISO_MIN.match(updated) else None
        if not re.match(r"^v\d{12}$", version):
            details.append(f"sw.js VERSION 형식이 vYYYYMMDDHHMM 이 아닙니다: {version!r}")
        if expect_v and version != expect_v:
            details.append(
                f"sw.js VERSION({version}) 이 meta.updated({updated}) 와 다릅니다. 배포 때 캐시를 같이 올려야 합니다 (기대 {expect_v})"
            )
        if self.expect_updated:
            expect_now = "v" + re.sub(r"[-T:]", "", self.expect_updated)
            if version != expect_now:
                details.append(f"sw.js VERSION 이 이번 배포 시각이 아닙니다: {version!r} (기대 {expect_now})")
        self.add("sw_cache_version", "FAIL" if details else "PASS", details)

    def run(self) -> int:
        load_err = self.load()
        if load_err or self.data is None:
            self.add("load", "FAIL", load_err or ["data.json 을 읽지 못했습니다"])
        else:
            self.add("load", "PASS", [])
            self.check_labels()
            self.check_tabs()
            self.check_dates()
            self.check_morning_style()
            self.check_privacy()
            self.check_watch_advice()
            self.check_goals()
            self.check_reads()
            self.check_related()
            self.check_sw_cache()

        failed = 0
        for name, status, details in self.results:
            extra = ""
            if details and status == "PASS":
                # PASS 에 붙은 WARN
                extra = ""
            print(f"{status}: {name}")
            for d in details:
                print(f"  - {d}")
            if status == "FAIL":
                failed += 1
        print()
        if failed:
            print(f"검사 실패: {failed}개 규칙")
            return 1
        print("검사 통과: 모든 규칙 PASS")
        return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="투자 게시판 배포 전 검사")
    p.add_argument("--root", default=None, help="앱 루트 (기본: tools/ 의 상위)")
    p.add_argument(
        "--expect-updated",
        default=os.environ.get("CHECK_EXPECT_UPDATED") or None,
        help="meta.updated 가 이 값(YYYY-MM-DDTHH:MM)과 같아야 함. 배포 스크립트가 넣습니다.",
    )
    args = p.parse_args(argv)
    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    return Checker(root, args.expect_updated).run()


if __name__ == "__main__":
    sys.exit(main())
