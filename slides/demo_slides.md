# Demo Slides - Autonomous AI Tutor Orchestrator

## Slide 1 - Title
Autonomous AI Tutor Orchestrator
One-line: LLM-driven middleware that maps student chat to educational tools.

## Slide 2 - Problem & Solution
Problem: Students need multi-tool tutoring flows; manual parameter mapping is brittle.
Solution: Orchestrator that extracts params, validates schemas, calls tools, normalizes outputs.

## Slide 3 - Architecture
FastAPI -> Orchestrator (ToolSelector, ParamExtractor, Validator, Adapter) -> Tool APIs
Show brief ASCII diagram.

## Slide 4 - Demo Steps
1) Student asks for practice problems (show extraction + quiz output)
2) Student requests notes (show notes output)
3) Ambiguous input -> show clarification flow

## Slide 5 - Next Steps & Metrics
Next: add schema onboarding UI, postgres-backed sessions, analytics.
Metrics: extraction accuracy, latency, success rate.
