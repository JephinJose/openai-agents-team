# OpenAI Agents Team

A small multi-agent system built with the OpenAI Agents SDK. Three agents hand off to each other to turn a request into a finished article.

- Triage: reads the user request and decides which specialist to route to
- Researcher: uses web search to find facts
- Writer: turns the research into a clean article

## Setup

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=sk-...
python team.py "write a short explainer on Mixture of Experts models"
```

## Why this approach

- Handoffs between agents are a first-class feature, no manual state machine to wire up
- Tracing is built in, so you can see exactly what each agent did
- Tools are just plain Python functions with type hints

## Notes

- `gpt-4o-mini` is enough for triage and writing, and is much cheaper than the larger models
- The web search tool is built into the SDK
- Handoff instructions matter a lot, a vague triage prompt routes to the wrong agent

## Not run

This needs a paid `OPENAI_API_KEY`, which isn't available in this environment, so it hasn't been executed end to end here. The code has been reviewed and cleaned up but not verified against live API calls.
