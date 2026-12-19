# Support Knowledge Assistant — Task 2

## Purpose
A local, simulated support assistant that retrieves relevant records from a CSV knowledge base and limits its response to retrieved evidence. It is a retrieval-grounded baseline, not a production chatbot or a hosted LLM integration.

## Source data and provenance
The assignment brief says to use `practice-data.csv`, but that file was not present in the supplied upload (only the one-page task brief PDF was available). Therefore `knowledge_base.csv` is **clearly labeled synthetic practice data**, authored solely to demonstrate the workflow. It is not a real customer dataset and must not be represented as the supplied practice-data.csv. Replace it with the authorized supplied/licensed CSV when available.

## Original-to-output workflow
1. Read authorized CSV records (`record_id`, `topic`, `content`, `category`).
2. Tokenize the user's question and each record.
3. Rank records by question-token overlap normalized by question length.
4. Select the strongest matching record(s).
5. Return only retrieved record text and source IDs.
6. If no record reaches the minimum relevance threshold, abstain and direct the user to the support channel recorded in the synthetic knowledge base.

## Assumptions and decisions
- CSV schema is assumed to contain the four columns listed above.
- Synthetic records are fictional and used only to exercise retrieval.
- A simple deterministic lexical retriever was chosen so the project runs offline with Python's standard library and is reproducible.
- Minimum relevance threshold is 0.20; related records are included when their score is at least 75% of the best score.
- The assistant does not invent policy, infer account-specific facts, or access external services.
- The assistant returns article wording rather than generating a free-form paraphrase, improving traceability.
- No API keys, credentials, personal information, or production systems are used.

## Setup
Requires Python 3.9+; no third-party packages are required.

```bash
python assistant.py "How can I reset my password?"
```

Run validation:
```bash
python -m unittest -v
```

Use a different authorized CSV:
```bash
python assistant.py "When will my refund arrive?" --kb path/to/practice-data.csv
```
The replacement CSV must have columns: `record_id,topic,content,category`.

## Demonstration
Question: `How can I reset my password?`

Expected retrieval: `KB001`  
Expected evidence: password reset steps and the 30-minute link expiry.  
Observed output: the assistant returns the KB001 text and lists `KB001` as its source.

Question: `Can you repair my laptop screen?`

Expected retrieval: no matching record; abstain.  
Observed output: the assistant says the knowledge base does not contain enough information and lists no source IDs.

## Validation evidence
Run `python -m unittest -v`. Three automated tests check:
1. Password reset query returns KB001 and its 30-minute expiry.
2. Refund timeline query returns KB002 and its five-business-day review window.
3. Unsupported laptop repair query abstains and returns no source IDs.

`validation_results.txt` records the captured test outcome from the packaged run.

## Limitations
- Keyword overlap is less capable than semantic/vector retrieval; synonyms and misspellings may be missed.
- This is retrieval + evidence display, not a connection to a hosted generative model. The assignment brief's phrase "integrate model" is demonstrated here as a safe, local baseline because no model endpoint or credentials were supplied.
- The synthetic dataset does not establish real company policies.
- The relevance threshold is heuristic and should be calibrated against a larger approved evaluation set.
- No authentication, conversation memory, monitoring, UI, or production deployment is included.

## Reproducibility
All required code and synthetic data are included. The project uses only Python's standard library and runs locally.
