"""Simulated application fraud / misrepresentation red-flag triage.
All data simulated; no production AML/fraud work claimed. Ground-truth
misrepresentation is generated first, red flags are then drawn with higher
rates for misrepresented cases, and a transparent flag-count triage is tested.
"""
import json, numpy as np, pandas as pd
rng = np.random.default_rng(20261229)
n = 8000
bad = rng.random(n) < 0.028
flags = {  # (rate if clean, rate if misrepresented)
 "income_mismatch_gt15pct": (0.045, 0.46),
 "employer_unverifiable": (0.030, 0.34),
 "document_inconsistency": (0.035, 0.40),
 "frequent_credit_enquiries": (0.070, 0.38),
 "round_trip_deposits": (0.020, 0.30),
 "address_mismatch": (0.040, 0.28),
}
df = pd.DataFrame({"misrepresented": bad})
sloppy = (~bad) & (rng.random(n) < 0.09)  # clean but poorly documented segment
for name,(pc,pb) in flags.items():
    rate = np.where(bad, pb, np.where(sloppy, pc*6, pc))
    df[name] = rng.random(n) < rate
flag_cols = list(flags)
df["flag_count"] = df[flag_cols].sum(axis=1)
def band(c):
    return "escalate" if c>=3 else ("enhanced_verification" if c>=1 else "straight_through")
df["triage"] = df.flag_count.apply(band)
esc = df[df.triage=="escalate"]; enh = df[df.triage=="enhanced_verification"]; st = df[df.triage=="straight_through"]
summary = {
 "n": n, "simulated": True,
 "misrepresented_count": int(bad.sum()), "misrepresented_pct": round(100*bad.mean(),2),
 "escalate_count": int(len(esc)), "escalate_pct": round(100*len(esc)/n,2),
 "escalate_capture_pct": round(100*esc.misrepresented.sum()/bad.sum(),2),
 "escalate_precision_pct": round(100*esc.misrepresented.mean(),2),
 "enhanced_count": int(len(enh)), "enhanced_capture_pct": round(100*enh.misrepresented.sum()/bad.sum(),2),
 "straight_through_pct": round(100*len(st)/n,2),
 "straight_through_missed": int(st.misrepresented.sum()),
 "review_all_workload_cut_pct": round(100*(1-len(esc)/n),2),
 "single_flag_precision_pct": round(100*df[df.flag_count==1].misrepresented.mean(),2),
 "two_flag_precision_pct": round(100*df[df.flag_count==2].misrepresented.mean(),2),
 "flag_rates_bad": {c: round(100*df[df.misrepresented][c].mean(),1) for c in flag_cols},
 "flag_rates_clean": {c: round(100*df[~df.misrepresented][c].mean(),1) for c in flag_cols},
}
print(json.dumps(summary, indent=2))
df.groupby("triage").agg(applications=("misrepresented","size"),
    misrepresented=("misrepresented","sum"),
    precision_pct=("misrepresented", lambda s: round(100*s.mean(),2))).to_csv("outputs/p2_by_triage.csv")
json.dump(summary, open("outputs/p2_summary.json","w"), indent=2)
