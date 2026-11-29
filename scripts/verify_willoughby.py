"""Willoughby et al.(2025) 논문 PDF와 data/ 의 CSV를 숫자 하나하나 대조한다.

논문 PDF는 저작권 때문에 저장소에 넣지 않았다. raw/HOW_TO_GET.md 를 보고 받은 뒤
    python scripts/verify_willoughby.py <논문 PDF 경로>
로 실행한다. 필요한 패키지: pandas, pymupdf
"""
import re
import sys
from pathlib import Path

import fitz  # pymupdf
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
NUM = re.compile(r"<?\d*\.\d+|<?\d+(?:,\d{3})*")


def norm(s: str) -> str:
    s = s.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("–", "-").replace("—", "-")
    return re.sub(r"\s+", " ", s)


def nums_after(text: str, label: str, start: int, k: int):
    i = text.find(norm(label), start)
    if i < 0:
        raise ValueError(f"표에서 행 이름을 못 찾음: {label!r}")
    j = i + len(norm(label))
    toks = [m.group(0) for m in NUM.finditer(text, j)][:k]
    return toks, j


def same(a, b) -> bool:
    a, b = str(a).strip(), str(b).strip()
    if a.startswith("<") or b.startswith("<"):
        return a == b
    return abs(float(a.replace(",", "")) - float(b.replace(",", ""))) < 1e-9


def fmt(v) -> str:
    return "" if pd.isna(v) else str(v)


def main(pdf_path: str) -> int:
    doc = fitz.open(pdf_path)
    page = {i + 1: norm(doc[i].get_text()) for i in range(len(doc))}
    checked, bad = 0, []

    def compare(where, got, expected):
        nonlocal checked
        for g, e in zip(got, expected):
            if e == "":
                continue
            checked += 1
            if not same(g, e):
                bad.append(f"{where}: CSV {e} / PDF {g}")

    # 표 1 (PDF 11쪽 = 논문 3373쪽)
    t1 = pd.read_csv(DATA / "willoughby2025_table1.csv", dtype=str)
    cols = ["full", "male", "female", "chi2_sex", "p_sex", "phi_sex", "age_18_29", "age_30plus", "chi2_age", "p_age", "phi_age"]
    cur = page[11].find("Table 1.")
    for _, r in t1.iterrows():
        got, cur = nums_after(page[11], r.item_en + " Yes", cur, len(cols))
        compare(f"표1 {r.item_id}", got, [fmt(r[c]) for c in cols])

    # 표 2 (PDF 13·14쪽 = 논문 3375·3376쪽)
    t2 = pd.read_csv(DATA / "willoughby2025_table2.csv", dtype=str)
    t2p = page[13] + " " + page[14]
    cur = t2p.find("Table 2.")
    for _, r in t2[t2.response == "Agree"].iterrows():
        got, cur = nums_after(t2p, r.item_en + " Disagree", cur, 16)
        dis = [got[0], got[1], got[2], got[6], got[7]]
        agree = [r.full, r.male, r.female, r.age_18_30, r.age_31plus]
        for d, a in zip(dis, agree):  # Disagree + Agree = 100 인지도 확인
            checked += 1
            if abs(float(d) + float(a) - 100) > 0.15:
                bad.append(f"표2 {r.item_id}: Disagree {d} + Agree {a} != 100")
        compare(f"표2 {r.item_id} 통계", got[3:6] + got[8:11],
                [r.stat_sex, r.p_sex, r.effect_sex, r.stat_age, r.p_age, r.effect_age])
        compare(f"표2 {r.item_id} Agree", got[11:16], agree)
    freq_cols = ["full", "male", "female", "stat_sex", "p_sex", "effect_sex", "age_18_30", "age_31plus", "stat_age", "p_age", "effect_age"]
    for _, r in t2[t2.item_id == "T2_sexconv"].iterrows():
        want = [fmt(r[c]) for c in freq_cols if fmt(r[c]) != ""]
        got, cur = nums_after(t2p, r.response, cur, len(want))
        compare(f"표2 빈도 {r.response}", got, want)
    for iid, label in [("T2_min_img", "pictures"), ("T2_min_chat", "simulate romantic partners")]:
        m = t2[(t2.item_id == iid) & (t2.response == "Mean")].iloc[0]
        s = t2[(t2.item_id == iid) & (t2.response == "SD")].iloc[0]
        got, cur = nums_after(t2p, label, cur, 16)
        compare(f"표2 {iid}", got, [m.full, s.full, m.male, s.male, m.female, s.female, m.stat_sex, m.p_sex, m.effect_sex,
                                    m.age_18_30, s.age_18_30, m.age_31plus, s.age_31plus, m.stat_age, m.p_age, m.effect_age])

    # 표 3 (PDF 16쪽) · 표 4 (PDF 17쪽)
    t34 = pd.read_csv(DATA / "willoughby2025_table3_4.csv", dtype=str)
    t3 = t34[t34.table == "3"]
    cur = page[16].find("Table 3.")
    for var in t3.variable.unique():
        rows = t3[t3.variable == var].set_index("model")
        want = []
        for mdl in ["AI images", "AI chatting", "AI pornography"]:
            want += [rows.loc[mdl, "estimate"], rows.loc[mdl, "se"]]
        got, cur = nums_after(page[16], var, cur, 6)
        compare(f"표3 {var}", got, want)
    t4 = t34[t34.table == "4"]
    cur = page[17].find("Table 4.")
    cur = page[17].find("Education", cur)  # 표 4에서 AI 변수 세 줄은 Education 다음에 나온다
    for var in ["AI images", "AI chatting", "AI pornography"]:
        rows = t4[t4.variable == var].set_index("model")
        want = [rows.loc["Depression", "estimate"], rows.loc["Depression", "se"],
                rows.loc["Life satisfaction", "estimate"], rows.loc["Life satisfaction", "se"]]
        got, cur = nums_after(page[17], var, cur, 4)
        compare(f"표4 {var}", got, want)

    # 본문에 나오는 숫자
    for p, phrase in [(1, "2,969"), (12, "(n = 821)"), (12, "(33%)"), (12, "43.3% believed"), (11, "almost one in five par- ticipants (18.8%)")]:
        checked += 1
        if phrase not in page[p]:
            bad.append(f"본문 {p}쪽에서 '{phrase}'를 못 찾음")

    print(f"대조한 숫자: {checked}개, 불일치: {len(bad)}개")
    for b in bad:
        print("  -", b)
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
