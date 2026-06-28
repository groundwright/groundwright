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

"""Core interfaces every Groundwright method implements.

A `Detector` scores an existing response for hallucination risk.
A `Mitigator` produces an improved response, and may call a `Detector` internally.

Keep these two interfaces separate rather than conflating them — many papers only do one half,
and a contributor implementing a pure detection method shouldn't be forced to also produce a
"fixed" response, and vice versa.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass
class DetectionResult:
    """Output of a Detector: a hallucination-risk score plus supporting evidence."""

    score: float  # 0.0 = fully trustworthy, 1.0 = high hallucination risk
    flagged_claims: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class MitigationResult:
    """Output of a Mitigator: an improved response plus a trace of how it got there."""

    response: str
    flagged: list[str] = field(default_factory=list)
    trace: list[dict[str, Any]] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


class Detector(ABC):
    """Base class for methods that score a response without rewriting it."""

    name: str = "unnamed_detector"

    def __init__(self, model: "ModelAdapter", **kwargs: Any) -> None:
        self.model = model
        self.config = kwargs

    @abstractmethod
    def detect(self, prompt: str, response: str, context: str | None = None) -> DetectionResult:
        """Score `response` (given `prompt` and optional grounding `context`)."""
        raise NotImplementedError

    @classmethod
    def load(cls, name: str, model: str, **kwargs: Any) -> "Detector":
        """Convenience constructor: Detector.load('selfcheckgpt', model='claude-sonnet-4-6')."""
        from groundwright.registry import get_detector  # local import avoids circular import

        detector_cls = get_detector(name)
        return detector_cls(model=ModelAdapter(model), **kwargs)


class Mitigator(ABC):
    """Base class for methods that produce an improved, verified response."""

    name: str = "unnamed_mitigator"

    def __init__(self, model: "ModelAdapter", detector: Detector | None = None, **kwargs: Any) -> None:
        self.model = model
        self.detector = detector
        self.config = kwargs

    @abstractmethod
    def run(self, prompt: str, context: str | None = None) -> MitigationResult:
        """Produce a (hopefully more faithful) response to `prompt`."""
        raise NotImplementedError

    @classmethod
    def load(cls, name: str, model: str, **kwargs: Any) -> "Mitigator":
        """Convenience constructor: Mitigator.load('chain_of_verification', model='gpt-4o-mini')."""
        from groundwright.registry import get_mitigator  # local import avoids circular import

        mitigator_cls = get_mitigator(name)
        return mitigator_cls(model=ModelAdapter(model), **kwargs)


class ModelAdapter:
    """Thin wrapper so methods never call a specific provider's SDK directly.

    Swapping `model="gpt-4o-mini"` for `model="claude-sonnet-4-6"` or
    `model="ollama/llama3.1:8b"` should require zero changes to any method's code.
    Real provider routing (e.g. via litellm) goes here once wired up.
    """

    def __init__(self, model: str) -> None:
        self.model = model

    def generate(self, prompt: str, **kwargs: Any) -> str:
        raise NotImplementedError("Wire this up to your model-calling library of choice.")

    def sample(self, prompt: str, n: int = 5, **kwargs: Any) -> list[str]:
        """Generate `n` independent samples — used by consistency-based detectors."""
        return [self.generate(prompt, **kwargs) for _ in range(n)]
