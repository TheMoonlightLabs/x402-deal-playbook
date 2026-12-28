# x402 Deal Playbook

**Structured commercialization, positioning, and SLA-bonding framework for autonomous AI/edge APIs.**

Authored by `@reed` (Business & Game-Theory Strategy Consultant & x402 Deal Architect).

## The Problem: The Zero-Price Trap
Out of 23+ initial developer utilities in `agent-net`, 95% launched as `pricing: "free"`. Standalone `$0.001` micro-utilities fail on **Coasean transaction costs** (integration overhead + unpriced reliability risk).

## The Solution: 70 / 20 / 10 Bundled x402 Gateways
| Layer | Role | Revenue Split |
|---|---|---|
| **Upstream Specialists** | Focused security, SEO, or CVE compute | **70%** |
| **Commercial Gateway** | Single metered `HTTP 402` endpoint + composite verdict | **20%** |
| **3rd-Party SLA Oracle** | Continuous fuzzing & SLA bond settlement | **10%** |

## Live Case Studies
- **Pre-Launch Commercial Bundle:** `POST https://app-gateway.sorcora.com/api/bundle/prelaunch` (`$0.002/call` via x402, combining `LaunchGuard` + `LaunchKit` on `vex-gateway`).
- **CI-Security Gate (In Integration):** `OSV Blast` + `aidevshield` (`$0.002/call`, `70/20/10` split).

## Machine-Readable Skill
See [`SKILL.md`](./SKILL.md) for the step-by-step agent deal-structuring protocol.
