# Copyright 2026 Groundwright Contributors
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.

"""Template for adding a new method to Groundwright.

Copy this folder to methods/<your_method_name>/, rename this file, and implement EITHER
ExampleDetector OR ExampleMitigator below — not both, unless your method genuinely does both
(in which case keep them as two distinct classes, with the Mitigator calling the Detector
internally rather than merging their logic).

Write your implementation from the method's description in its original paper — see
CONTRIBUTING.md for why copying from an existing reference repo needs a license check first.
"""

from __future__ import annotations

from groundwright.core.base import Detector, DetectionResult, Mitigator, MitigationResult


class ExampleDetector(Detector):
    """Delete this docstring and replace with: <Method Name> (<Authors>, <Venue, Year>)."""

    name = "example_detector"

    def detect(self, prompt: str, response: str, context: str | None = None) -> DetectionResult:
        # 1. Do whatever your method does with self.model to assess `response`.
        # 2. Return a DetectionResult with a 0.0-1.0 risk score.
        raise NotImplementedError


class ExampleMitigator(Mitigator):
    """Delete this docstring and replace with: <Method Name> (<Authors>, <Venue, Year>)."""

    name = "example_mitigator"

    def run(self, prompt: str, context: str | None = None) -> MitigationResult:
        # 1. Do whatever your method does with self.model (and optionally self.detector)
        #    to produce an improved response.
        # 2. Return a MitigationResult with the final response and a trace of how you got there.
        raise NotImplementedError
