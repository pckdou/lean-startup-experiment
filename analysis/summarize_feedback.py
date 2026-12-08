import json, glob, pathlib

ds = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob("data/feedback/*.json"))]
n = len(ds)
avg = sum(d["usability_score"] for d in ds) / n
reuse = sum(bool(d["would_use_again"]) for d in ds)
model = ds[0].get("llm_model", "Claude")

def cell(x):
    return str(x).replace("|", "/").replace("\n", " ")

lines = [
    "# 페르소나 피드백 요약", "",
    f"- 생성 LLM: Gemini (`{model}`) / 페르소나 수: {n}명",
    f"- 평균 사용성 점수: **{avg:.1f} / 5**",
    f"- 점수 분포: 최저 {min(d['usability_score'] for d in ds)}점 ~ 최고 {max(d['usability_score'] for d in ds)}점", "",
    "| ID | 페르소나 | 점수 | 재사용 | 주요 불만 | 주요 제안 |",
    "|---|---|---|---|---|---|",
]
for d in ds:
    pain = d["pain_points"][0] if d.get("pain_points") else "-"
    sug = d["suggestions"][0] if d.get("suggestions") else "-"
    lines.append(f"| {d['persona_id']} | {cell(d.get('persona_name',''))} | {d['usability_score']} | "
                 f"{'O' if d['would_use_again'] else 'X'} | {cell(pain)} | {cell(sug)} |")

lines += ["", "## 페르소나별 한 줄 코멘트", ""]
for d in ds:
    lines.append(f"- **{d['persona_id']} {d.get('persona_name','')}**: {cell(d.get('comment',''))}")

out = pathlib.Path("docs/04-persona-feedback-summary.md")
out.write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))