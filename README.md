# THANOS — MATANGI 6-Model AI Orchestrator

**One builds. The others think. Together, they turn ideas into working systems.**

THANOS is a MATANGI-owned control plane for routing work across six model providers.

| Model | Primary role | Provider |
|---|---|---|
| Claude | Code generation and software engineering | Anthropic |
| GPT | Planning, reasoning and review | OpenAI |
| Grok | Alternative analysis and research | xAI |
| Gemini | Multimodal and long-context tasks | Google |
| DeepSeek | Technical reasoning and coding | DeepSeek |
| Kimi | Long-document and context-heavy analysis | Moonshot AI |

## GPT Mind Stone — selected model

Default: `gpt-6.3-astra`, OpenAI's documented flagship model for demanding coding, reasoning, design and research tasks (checked against the official API model catalog on 2026-12-21).

This is a model selection in configuration, not proof that API access is active. The selected OpenAI project must have access to the model and a valid server-side key. No automatic downgrade is performed. The flagship model has a higher token cost than the general-purpose model; set usage limits before live execution.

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
The repository is an initial scaffold. The GPT flagship model ID is selected in configuration, but model execution, provider adapters, authentication, persistence, test execution, deployment and security review are not yet complete.

## MATANGI execution rule
Target workflow: approximately 30% connected orchestration and 70% CLI engineering. GitHub is the source of truth. Changes should be made on feature branches, tested locally, reviewed, and only then merged or deployed.
