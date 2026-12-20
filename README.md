# THANOS — MATANGI 6-Model AI Orchestrator

**One builds. The other thinks. Together, they turn ideas into working systems.**

THANOS is a MATANGI-owned control plane for routing work across six model providers:

| Model | Primary role | Provider |
|---|---|---|
| Claude | Code generation and software engineering | Anthropic |
| GPT | Planning, reasoning and review | OpenAI |
| Grok | Alternative analysis and research | xAI |
| Gemini | Multimodal and long-context tasks | Google |
| DeepSeek | Technical reasoning and coding | DeepSeek |
| Kimi | Long-document and context-heavy analysis | Moonshot AI |

These are intended roles, not a claim that every provider is connected. Provider access, model IDs, pricing, rate limits and API compatibility must be configured and verified separately.

## MVP
1. Single task intake endpoint.
2. Explicit task routing to a selected provider.
3. Role-based routing defaults, editable in configuration.
4. Independent second-model review for high-impact outputs.
5. Provider health and error reporting.
6. One operator dashboard for task status and provider configuration.
7. Secrets supplied only through environment variables; never committed to Git.

## Architecture
- Control plane: FastAPI service exposes task, provider-health and configuration endpoints.
- Provider adapters: one adapter per provider; credentials and model IDs are environment configuration.
- Orchestrator: routes a task to one primary model, then optionally sends the result and rubric to a reviewer model.
- Dashboard: lightweight web UI consumes the API.
- Audit: record provider, model ID, duration, status and token/cost metadata when available. Do not log prompts or secrets by default.

## Security
- Never commit API keys, cookies, access tokens or .env.
- Use separate provider keys with least privilege and spending limits.
- The OpenAI key pasted into this chat on 2026-12-21 must be revoked and replaced before OpenAI calls are enabled.
- Keep provider calls disabled until credentials are configured on the deployment host.
- Do not expose the API publicly without authentication, rate limits and HTTPS.

## Local setup
Requires Python 3.11+.

    python -m venv .venv
    source .venv/bin/activate
    pip install -e .
    cp .env.example .env
    uvicorn thanos.main:app --reload

Open http://127.0.0.1:8000/docs for the API schema.

## Current implementation status
This repository is the initial scaffold. It is not yet a production-ready six-provider system. Provider adapters, authentication, persistence, dashboard integration, tests, deployment and security review must be completed and verified before production use.

## MATANGI execution rule
Target workflow: approximately 30% connected orchestration and 70% CLI engineering. GitHub is the source of truth. Changes should be made on feature branches, tested locally, reviewed, and only then merged or deployed.