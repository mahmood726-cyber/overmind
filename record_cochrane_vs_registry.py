"""Wire the Cochrane-vs-registry measurement into the shared fact store.
Run from C:\\overmind so the `overmind` package resolves."""
from overmind.factstore import open_shared, Provenance

fs = open_shared(lane="cochrane-vs-registry")
SRC = "C:/Projects/COCHRANE-VS-REGISTRY-2026-07-13.md"
LANE = "cochrane-vs-registry"

ids = {}
# Funnel facts (REAL, deterministic from pairwise70 + AACT 2026-04-12)
ids['cells'] = fs.assert_fact("cvr.cochrane_trial_cells", 5395,
    provenance=Provenance.REAL, source_locator="pairwise70_rich.csv distinct (review_id,study)", lane=LANE)
ids['linkable'] = fs.assert_fact("cvr.linkable_to_nct", 1393,
    provenance=Provenance.REAL, source_locator=SRC+"#funnel; link_trials.py DERIVED/RESULT+Ngate", lane=LANE,
    derivation="first-author+year match, N-gate, fail-closed on ambiguity")
ids['results_posted'] = fs.assert_fact("cvr.linked_with_results_posted", 361,
    provenance=Provenance.REAL, source_locator=SRC+"#funnel", lane=LANE,
    derivation="of 1393 linked, AACT results_first_posted_date not null (6.7% of 5395)")
ids['comparable'] = fs.assert_fact("cvr.clean_comparable_cells", 10,
    provenance=Provenance.REAL, source_locator=SRC+"#the-10-clean-comparable-cells; comparable_final.json", lane=LANE,
    derivation="same construct+timepoint+arms+denominators, hand+Codex verified")

# HEADLINE — confirms/refutes Mahmood's registry-first thesis -> needs refutation criterion + cross-family verify
ids['agree'] = fs.assert_fact("cvr.comparable_agreements", 10,
    provenance=Provenance.REAL, source_locator=SRC+"#headline", lane=LANE,
    derivation="exact per-arm agreement Cochrane vs registry in the 10 comparable cells",
    confirms_hypothesis=True,
    hypothesis="Registry-first is a BETTER copy than Cochrane's rung-3 extraction (fewer wrong numbers).",
    refutation_criterion=("REFUTED as 'registry catches Cochrane errors' if, among linkable+comparable cells, "
        "Cochrane agrees with the registry in >=95% (genuine-error disagreement <5%). Observed 10/10 agree, "
        "0 genuine errors => the transcription-accuracy advantage is SMALL/UNPROVEN. Null reported first line."))
ids['errors'] = fs.assert_fact("cvr.genuine_cochrane_transcription_errors_in_comparable_set", 0,
    provenance=Provenance.REAL, source_locator=SRC+"#headline", lane=LANE,
    derivation="0 of 10; raw-run 'disagreements' were 100% our linkage FP or diff-outcome/timepoint/population artifacts")
ids['fp'] = fs.assert_fact("cvr.matcher_false_positives_confirmed", 2,
    provenance=Provenance.REAL, source_locator=SRC+"#matcher-fp", lane=LANE,
    derivation="Carson1998->NCT02684851, Hartnoll2000->NCT04035564; both BACKGROUND-ref FPs; eliminated by DERIVED/RESULT filter; residual FP in final 10 = 0")

# Seed case: real but not registry-adjudicable
ids['seed'] = fs.assert_fact("cvr.seed_case_suzuki_101of101", "REAL Cochrane transcription error (arm-N in events col); trials have NO posted CT.gov results => not in comparable denominator",
    provenance=Provenance.REAL, source_locator="CD015721_pub2; Codex-confirmed prior session", lane=LANE,
    derivation="phenomenon exists; rate not estimable from registry-posted-results path")

# Cross-family verification of the headline (anthropic Claude + openai Codex/GPT-5)
for k in ('agree','errors','fp','comparable','results_posted','linkable','cells'):
    try:
        fs.verify(ids[k], families=["anthropic","openai"], reviewer="claude+codex-gpt5",
                  detail="Codex independent adversarial pass: caught Ashare triage bug (strengthened null); "
                         "Goldstone 'error' was hallucinated registry outcome, rejected vs AACT source.")
    except Exception as e:
        print(f"verify {k}: {type(e).__name__}: {e}")

print("recorded ids:", ids)
# read-back proof
print("consume agree:", fs.consume_verified("cvr.comparable_agreements", lane=LANE))
print("consume errors:", fs.consume_verified("cvr.genuine_cochrane_transcription_errors_in_comparable_set", lane=LANE))
