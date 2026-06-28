# Groundwright

**An open, extensible platform for testing and comparing methods that reduce LLM hallucination.**

Groundwright provides a common `Detector` / `Mitigator` interface so that researchers can plug in
their own hallucination-mitigation method, benchmark it against established public datasets, and
compare it side-by-side with every other method on the platform — without everyone reinventing
their own evaluation harness from scratch.

This project is vendor-neutral and model-agnostic: it works against any LLM (closed API or
self-hosted open-weight), and it doesn't favor any one detection approach over another. The goal
is to be the shared, independent reference point for "does this method actually work," not a
product that competes for your production traffic.

## Why this exists

Hallucination-mitigation research is fragmented — every paper proposes a method and evaluates it
on its own benchmark with its own baselines, which makes it genuinely hard to know which
techniques actually help, and under what conditions. Groundwright exists to make that comparison
cheap and reproducible.

## Quick start

```bash
pip install groundwright
```

```python
from groundwright import Mitigator

mitigator = Mitigator.load("chain_of_verification", model="claude-sonnet-4-6")
result = mitigator.run(prompt="Who won the 1986 Nobel Prize in Physics?")

print(result.response)   # the verified answer
print(result.flagged)    # claims it couldn't confirm
print(result.trace)      # the draft → verify → revise steps
```

Or run the full benchmark suite from the CLI:

```bash
groundwright run --methods selfcheckgpt,semantic_entropy,cove,debate \
                  --datasets halueval,truthfulqa,factscore_bio \
                  --model gpt-4o-mini
```

## v1 methods

| Method | Type | Source |
|---|---|---|
| SelfCheckGPT | Detector | Manakul, Liusie & Gales, EMNLP 2023 |
| Semantic Entropy | Detector | Kuhn, Gal & Farquhar, ICLR 2023 / Farquhar et al., Nature 2024 |
| Chain-of-Verification | Mitigator | Dhuliawala et al., Meta AI, ACL Findings 2024 |
| Multiagent Debate | Mitigator | Du, Li, Torralba, Tenenbaum & Mordatch, ICML 2024 |
| FActScore | Detector | Min et al., EMNLP 2023 |
| Plain RAG | Mitigator (baseline) | — |

See [`methods/`](./methods) for implementations and [`docs/`](./docs) for the full architecture
writeup.

## v1 datasets

TruthfulQA, SimpleQA, HaluEval, FActScore-bio, and RAGTruth/HaluBench — chosen for broad task-type
coverage (open QA, labeled hallucination, claim verification, RAG faithfulness) with no licensing
friction. See [`datasets/README.md`](./datasets/README.md) for details and loaders.

## Contributing

Contributions — new methods, new datasets, bug fixes — are very welcome. Please read
[`CONTRIBUTING.md`](./CONTRIBUTING.md) before opening a pull request; it covers the contributor
license agreement (required once, on your first PR) and the license-header convention.

## License

Apache License 2.0 — see [`LICENSE`](./LICENSE).
