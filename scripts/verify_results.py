"""Recompute the results reported in the paper from the files in this package.

Python 3.8 or later, standard library only:  python scripts/verify_results.py
"""
import csv
import os
import re
import statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RQ = {"C1": "RQ2", "C2": "RQ2", "C3": "RQ2", "C4": "RQ2", "C5": "RQ2", "C7": "RQ2", "C6": "RQ3"}
PAIR = re.compile(r"(?:^|;\s*)([^;|]*?)\s([\d,]+\.\d+) vs ([\d,]+\.\d+) \((\d+\.\d+)%\)")


def rows(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def num(s):
    return float(s.replace(",", ""))


res = rows("results", "case_study", "results.csv")
ok = [r for r in res if r["verdict"] == "CORRECT"]
print("CASE STUDY")
print(f"  Correct answers: {len(ok)} of {len(res)}")
for c in sorted({r["category"] for r in res}):
    n = [r for r in res if r["category"] == c]
    print(f"    {c}: {sum(r['verdict'] == 'CORRECT' for r in n)} of {len(n)}")
for q in ("RQ2", "RQ3"):
    n = [r for r in res if RQ[r["category"]] == q]
    print(f"    {q}: {sum(r['verdict'] == 'CORRECT' for r in n)} of {len(n)}")
print("  Missed:", ", ".join(f"{r['query']} ({r['verdict']})" for r in res if r["verdict"] != "CORRECT"))

figs = []
for r in res:
    for label, sys_val, ref_val, dev in PAIR.findall(r["figures"]):
        if not label.strip().startswith("share"):
            figs.append((r["query"], num(sys_val), num(ref_val), float(dev)))
print(f"  Carbon figures compared: {len(figs)}, from {min(f[2] for f in figs):,.1f} to {max(f[2] for f in figs):,.1f} kgCO2e,"
      f" largest deviation {max(f[3] for f in figs):.2f}%")
with_fig = [r for r in res if r["precision"] not in ("", None)]
print(f"  Answers with a figure: {len(with_fig)}; highlighting precision {statistics.mean(float(r['precision']) for r in with_fig):.2f},"
      f" recall {statistics.mean(float(r['recall']) for r in with_fig):.2f}")
print(f"  Questions without a figure: {len(res) - len(with_fig)}")

cc = rows("results", "case_study", "category_choices.csv")
agree = sum(r["match"].strip().lower() in ("yes", "true", "1", "match") for r in cc)
print(f"  EC3 category choices agreeing with the key: {agree} of {len(cc)} ({agree / len(cc):.2f})")

lat = rows("results", "case_study", "stage_latency.csv")
def med(col):
    v = [float(r[col]) / 1000 for r in lat if r[col] not in ("", None)]
    return statistics.median(v), max(v)
for col, name in (("total_ms", "answer, from the end of speech"), ("speech_to_text_ms", "speech-to-text"),
                  ("interpreter_ms", "query interpretation"), ("ec3_ms", "EC3 retrieval"), ("matcher_ms", "category matching")):
    m, mx = med(col)
    print(f"  Time, {name}: median {m:.1f} s, max {mx:.1f} s")

tok = rows("results", "case_study", "tokens.csv")
tin = sum(int(r["interpreter_input_tokens"]) + int(r["matcher_input_tokens"]) for r in tok)
tout = sum(int(r["interpreter_output_tokens"]) + int(r["matcher_output_tokens"]) for r in tok)
cost = tin * 2 / 1e6 + tout * 10 / 1e6
print(f"  Tokens over {len(tok)} answered questions: {tin:,} input, {tout:,} output; about US${cost:.2f}"
      f" at US$2 and US$10 per million input and output tokens")

print("DEMONSTRATION")
for f, name in (("carbon_readiness_export_results.csv", "Carbon Readiness export"),
                ("answers_withheld_results.csv", "Carbon Readiness export, designer's answers withheld"),
                ("reunixchange_export_results.csv", "ReUniXchange export")):
    d = rows("results", "demonstration", f)
    print(f"  {name}: {sum(r['verdict'] == 'CORRECT' for r in d)} of {len(d)} correct")
na = rows("results", "demonstration", "answers_withheld_no_answer_key_results.csv")
kinds = ("COMPLETE", "WITHHELD", "PARTIAL, STATED", "NOT SUPPORTED")
print("  Answers withheld, against what that export supports: " +
      ", ".join(f"{k.lower()} {sum(r['verdict_no_answer'] == k for r in na)}" for k in kinds) +
      " (" + ", ".join(f"{r['paper']} {r['verdict_no_answer'].lower()}" for r in na) + ")")
rec = rows("results", "demonstration", "answers_withheld_reconstruction.csv")
changed = sorted({r["item"].split(" ", 1)[1] for r in rec if r["record"] == "material"})
check = next(r for r in rec if r["record"] == "check" and r["item"] == "unchanged fields")
print(f"  Reconstruction: changed materials {len(changed)} ({', '.join(changed)}); fields compared/differing "
      f"{check['carbon_readiness_export']}")
dec = rows("results", "demonstration", "answers_withheld_llm_decisions.csv")
for kind in ("interpreted scope", "EC3 category"):
    d = [r for r in dec if r["decision"] == kind]
    print(f"  LLM decisions, {kind}: the same in both runs for {sum(r['same'] == 'yes' for r in d)} of {len(d)}")
