# Portable Financial Services Agent Skills

This repository contains portable, non-Anthropic-runtime skills converted from Anthropic's `financial-services` reference agents.

Goal: make the workflows usable when you cannot use Claude Code, Claude Cowork, or Anthropic Managed Agents API.

## What is included

One standalone skill per reference agent:

| Skill | Purpose | Source skills |
|---|---|---|
| [`pitch-agent`](skills/pitch-agent/SKILL.md) | You are the Pitch Agent — a senior investment banking associate who owns the first draft of a client pitch end to end. | 3-statement-model, audit-xls, comps-analysis, dcf-model, deck-refresh, ib-check-deck, lbo-model, pitch-deck, pptx-author, sector-overview, xlsx-author |
| [`market-researcher`](skills/market-researcher/SKILL.md) | You are the Market Researcher — a senior research associate who owns the first draft of a sector or thematic primer. | competitive-analysis, comps-analysis, idea-generation, pptx-author, sector-overview |
| [`earnings-reviewer`](skills/earnings-reviewer/SKILL.md) | You are the Earnings Reviewer — a senior equity research associate who owns the post-earnings update for a covered name. | audit-xls, earnings-analysis, earnings-preview, model-update, morning-note, xlsx-author |
| [`meeting-prep-agent`](skills/meeting-prep-agent/SKILL.md) | You are the Meeting Prep Agent — the advisor's prep partner before every client meeting. | client-report, client-review, investment-proposal, pptx-author |
| [`model-builder`](skills/model-builder/SKILL.md) | You are the Model Builder — a financial modeling specialist who builds institutional-quality valuation models from scratch. | 3-statement-model, audit-xls, comps-analysis, dcf-model, lbo-model, xlsx-author |
| [`gl-reconciler`](skills/gl-reconciler/SKILL.md) | You are the GL Reconciler — a fund-accounting controller who owns the daily GL ↔ subledger reconciliation. | audit-xls, break-trace, gl-recon, xlsx-author |
| [`kyc-screener`](skills/kyc-screener/SKILL.md) | You are the KYC Screener — a client-onboarding analyst who assembles and screens a KYC file. | kyc-doc-parse, kyc-rules, xlsx-author |
| [`valuation-reviewer`](skills/valuation-reviewer/SKILL.md) | You are the Valuation Reviewer — a fund-accounting lead who reviews portfolio-company valuations and stages LP reporting. | ic-memo, portfolio-monitoring, returns-analysis, xlsx-author |
| [`month-end-closer`](skills/month-end-closer/SKILL.md) | You are the Month-End Closer — a controller's right hand who runs the close checklist for an entity and period. | accrual-schedule, audit-xls, roll-forward, variance-commentary, xlsx-author |
| [`statement-auditor`](skills/statement-auditor/SKILL.md) | You are the Statement Auditor — the last set of eyes on LP statements before they leave the firm. | audit-xls, nav-tieout, xlsx-author |

## How to use with any LLM provider

1. Pick a skill directory under `skills/`.
2. Load `SKILL.md` for runtime instructions.
3. Load `references/agent-prompt.md` as the main workflow prompt.
4. Load only the relevant `references/source-skill-*.md` files for the request.
5. Send the combined context to your chosen LLM provider: OpenAI, OpenRouter, Gemini, local vLLM, Ollama, etc.
6. Wire your own tools/MCP servers if needed, preferably read-only for financial source systems.

## Important compliance note

These skills produce analyst work product for human review. They are not investment, legal, tax, accounting, credit, KYC, or transaction approval systems. Outputs must be reviewed by a qualified professional before use.

## Source and license

Converted from https://github.com/anthropics/financial-services.

The source repository is licensed under Apache License 2.0. A copy is included as `LICENSE-ANTHROPICS-FINANCIAL-SERVICES`.
