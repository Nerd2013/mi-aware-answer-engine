# MI-Aware Answer Engine

A Model-Internals-Aware answer gating system that decides whether an LLM
response should be trusted, qualified, or rejected based on **model behavior**,
not fluency.

## Phase 2 Status

- ✅ Phase 1: Decision rules (frozen)
- ✅ Phase 2: Stability-based instrumentation
- ❌ Phase 3: Entropy & logits (not started)

## Core Idea

If a model cannot consistently agree with itself on core facts across
independent runs, the system must not present the answer as authoritative.

## Non-goals (by design)

- No factual verification
- No RAG
- No agents
- No chain-of-thought