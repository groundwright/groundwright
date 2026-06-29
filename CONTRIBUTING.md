# Contributing to Groundwright

Thanks for considering a contribution. This document covers what's required before a pull
request can be merged, and how to add a new method or dataset.

## Before your first pull request

1. **Sign the Contributor License Agreement (CLA).** Read [`CLA.md`](./CLA.md), then post the
   following comment on your pull request (exact phrase, as-is):

   > I have read the CLA Document and I hereby sign the CLA

   The CLA Assistant bot will record your signature in `signatures/cla.json` and mark the check
   green. This is a one-time step per GitHub account — subsequent PRs are recognised
   automatically.
2. **Read the license-header rule below** and apply it to any new source file.

## Every contribution should

- **Be your own work, written from the method's description in its paper.** Several v1 methods
  (SelfCheckGPT, Chain-of-Verification, FActScore, etc.) have official reference implementations
  on GitHub from the original authors. Treat those repos as a reference for understanding the
  algorithm, not a source to copy from — their licenses may not be compatible with this project's
  Apache 2.0 license (and some have no license at all, which legally means "all rights reserved").
  If you do want to adapt code from an existing repo, check its license first and say so explicitly
  in your PR description.
- **Carry the Apache 2.0 file header.** Add this to the top of every new source file:

  ```
  Copyright [yyyy] [your name]

  Licensed under the Apache License, Version 2.0 (the "License");
  you may not use this file except in compliance with the License.
  You may obtain a copy of the License at

      http://www.apache.org/licenses/LICENSE-2.0

  Unless required by applicable law or agreed to in writing, software
  distributed under the License is distributed on an "AS IS" BASIS,
  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
  ```

- **Disclose meaningful AI-assisted code.** If a substantial portion of your PR was written with
  an AI coding tool, note it in the PR description. This costs nothing now and avoids ambiguity
  later.
- **Flag dataset licensing.** If you're adding a new benchmark/dataset, note its license and any
  usage restrictions (some academic datasets are gated or research-use-only) in
  `datasets/README.md` rather than assuming it's freely redistributable.

## Adding a new method

1. Copy `methods/_template/` to `methods/<your_method_name>/`.
2. Implement either the `Detector` or `Mitigator` interface from `core/base.py` — don't conflate
   the two. A `Detector` scores an existing response; a `Mitigator` produces an improved one (and
   may call a `Detector` internally).
3. Add a short `README.md` inside your method's folder citing the paper it's based on.
4. Add a test in `tests/` that runs your method against at least one of the existing dataset
   loaders.
5. Open a PR. The template will walk you through the checklist above.

## Adding a new dataset

1. Add a loader under `datasets/`, following the existing loader interface.
2. Document its license, size, and what failure mode it tests (factuality vs. faithfulness vs.
   hallucination — these are distinct and the benchmark schema tracks them separately) in
   `datasets/README.md`.

## Development setup

```bash
git clone https://github.com/groundwright/groundwright.git
cd groundwright
pip install -e ".[dev]"
pytest
```
