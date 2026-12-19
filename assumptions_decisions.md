# Assumptions and Decisions

1. **Input authority:** `inputs/practice-data.csv` is the supplied Task 3 evaluation input. Its five columns are preserved: `case_id`, `intent`, `question`, `reference_answer`, and `expected_action`.
2. **Held-out interpretation:** The supplied Task 3 rows are treated as held-out evaluation cases and are evaluated against the separate Task 2 synthetic knowledge base.
3. **No silent data changes:** All 24 rows are retained, including repeated questions. There are three unique question patterns repeated eight times each.
4. **Action labels:** The supplied `expected_action` is the ground-truth action label.
5. **Observed action mapping:** The Task 2 assistant has no explicit action field. Its `grounded` flag and source IDs are used to infer action: no grounding => abstain; KB005 => route to support; other grounded source => answer.
6. **Scoring:** Exact expected-action match is counted as correct. Score = 8 / 24 = 33.33%.
7. **Baseline integrity:** Task 2 source code and knowledge base are preserved unchanged so the evaluation reports baseline behavior.
8. **Synthetic-only environment:** The project uses fictional practice data and a synthetic knowledge base, locally, with no credentials or production services.
9. **Limitations:** Action-level matching does not fully grade semantic answer quality. Repeated rows reduce evaluation diversity. Keyword matching can miss paraphrases and can retrieve irrelevant records.
