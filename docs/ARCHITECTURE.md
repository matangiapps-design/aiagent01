# THANOS Architecture and Execution Plan

## Model roles
- Claude: implementation and code review.
- GPT: task decomposition, planning, synthesis and final reasoning.
- Grok: independent challenge and alternative hypotheses.
- Gemini: image/audio/video and other multimodal tasks when supported.
- DeepSeek: code-focused and technical reasoning.
- Kimi: long-document and context-heavy analysis.

These are routing defaults only. The operator can override provider/model choices per task. Exact model identifiers must be selected from each provider's current API catalog.

## Request lifecycle
1. User submits a task and selects a primary model or routing policy.
2. Router validates request size, authentication, budget and provider configuration.
3. Primary provider executes the task.
4. Optional reviewer receives the output plus a bounded review rubric.
5. Synthesizer returns the primary output with reviewer findings and unresolved disagreements.
6. Audit record stores provider/model identifiers, timestamps, status and usage metadata, not raw secrets.

## Required production components
- Authenticated API with per-user roles and request quotas.
- Six real provider adapters with timeout, retry, rate-limit and error normalization.
- Task persistence and resumable jobs.
- Policy-based routing and explicit user override.
- Cross-model review with disagreement handling; a reviewer must not silently overwrite the primary answer.
- Cost controls, usage ledger and provider circuit breakers.
- Dashboard with provider connection state, task history, model selection and review results.
- Unit/integration tests, dependency scanning, secret scanning and deployment checks.

## Safety and operations
- API keys are server-side environment secrets only.
- Never expose provider credentials to browser code.
- Never accept arbitrary tool execution from a model without a permission gate.
- Human approval required before external publishing, payments, deletion, production deploys or irreversible actions.
- Add per-provider spending caps and a global kill switch before enabling live execution.

## Current status
The current code provides health, provider-configuration visibility and a routing-preview endpoint only. It does not yet call any model API, persist tasks, authenticate users in production, or run a second-model review. The dashboard is a static shell. Run tests and inspect the deployment environment before calling this usable.