# Datasets

Each dataset loader added here should document, in this file:

- **What it measures** — factuality (parametric knowledge), faithfulness (grounded in provided
  context), or hallucination (labeled), since these are distinct failure modes that need separate
  benchmarks rather than being used interchangeably.
- **License / access** — most v1 datasets below are freely loadable via Hugging Face `datasets`;
  flag anything gated or research-use-only here rather than assuming it's redistributable.

## v1 datasets

| Dataset | Measures | Size | Access |
|---|---|---|---|
| TruthfulQA | Factuality | 817 questions, 38 categories | Open, HF `datasets` |
| SimpleQA | Factuality | 4,326 short fact-seeking questions | Open, GitHub |
| HaluEval | Hallucination (labeled) | 10,000 samples (QA, dialogue, summarization) | Open, HF `datasets` |
| FActScore-bio | Hallucination (claim-level) | Wikipedia biographies | Open, GitHub |
| RAGTruth / HaluBench | Faithfulness | 15k context-QA triplets across domains | Open, HF `datasets` |

## Adding a dataset

1. Add a loader module here following the existing loader interface in `core/base.py`.
2. Add a row to the table above.
3. Note any caveat about saturation (some older QA benchmarks are increasingly easy for frontier
   models and give weak signal) directly in your loader's docstring.
