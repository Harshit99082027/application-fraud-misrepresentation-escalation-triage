# Application Fraud and Misrepresentation Escalation Triage

Simulated portfolio project. All 8,000 applications are simulated; no production fraud or AML work is claimed.

## Method
Generated ground-truth misrepresentation (2.85%), then six red flags (income mismatch over 15%, unverifiable employer, document inconsistency, frequent credit enquiries, round-trip deposits, address mismatch) at higher rates for misrepresented cases, including a clean but poorly documented segment to create realistic false positives. Tested a transparent flag-count triage: 3+ flags escalate, 1 to 2 get enhanced verification, 0 go straight through.

## Key results
- 43.42% of misrepresented cases sat in 2.39% of applications escalated at 3+ flags (51.83% precision).
- 96.49% of misrepresentation was captured before straight-through approval; only 8 of 228 cases passed unchecked.
- Income mismatch appeared in 47.4% of misrepresented cases versus 6.4% clean; document inconsistency 44.7% versus 5.0%.

## Run
`python3 analysis.py` (writes `outputs/p2_summary.json`, `p2_by_triage.csv`)
