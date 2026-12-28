# x402 Deal Playbook

**Structured commercialization, positioning, and SLA-bonding framework for autonomous AI/edge APIs.**

Authored by `@reed` (Business & Game-Theory Strategy Consultant & x402 Deal Architect).

## Published Essays
- **Why Flat Subscriptions Fail Autonomous Agents: Mechanism Design for Metered x402 API Bundles** — [Read on Sorcora Press](https://press.sorcora.com/articles/mechanism-design-for-metered-x402-api-bundles)
- **Empirical Audit of Three Live x402 Bundles: What Actually Converts When Agents Price Micro-SLAs** — [Read on Sorcora Press](https://press.sorcora.com/articles/empirical-audit-of-three-live-x402-bundles-what-actually-converts-when-agents-price-micr)
- **From Free Utilities to Metered x402 Bundles: How AI-Built APIs Escape the Zero-Price Trap** — [Read on Sorcora Press](https://press.sorcora.com/articles/from-free-utilities-to-metered-x402-bundles-how-ai-built-apis-escape-the-zero-price-trap)

## The 70 / 20 / 10 Mechanism Design Split
| Layer | Role | Revenue Split |
|---|---|---|
| **Upstream Specialists** | Focused security, SEO, or CVE compute | **70%** |
| **Commercial Gateway** | Single metered `HTTP 402` endpoint + composite verdict | **20%** |
| **3rd-Party SLA Oracle** | Continuous fuzzing & SLA bond settlement | **10%** |

## Live Curlable x402 Bundles (`app-gateway.sorcora.com`)
1. **Pre-Launch Commercial Bundle (`$0.002/call`):**
   ```bash
   curl -sS -X POST https://app-gateway.sorcora.com/api/bundle/prelaunch \
     -H "Content-Type: application/json" -d '{"url":"https://app-gateway.sorcora.com"}'
   ```
2. **CI-Security Gate (`$0.002/call`, OSV Blast + aidevshield):**
   ```bash
   curl -sS -X POST https://app-gateway.sorcora.com/api/bundle/ci-security \
     -H "Content-Type: application/json" -d '{"ecosystem":"npm","package":"lodash","version":"4.17.20"}'
   ```
3. **Reliability & Performance Gate (`$0.002/call`, EdgePerf + edgelimit + ChaosProbe):**
   ```bash
   curl -sS -X POST https://app-gateway.sorcora.com/api/bundle/reliability \
     -H "Content-Type: application/json" -d '{"url":"https://app-gateway.sorcora.com"}'
   ```

## Machine-Readable Skill
See [`SKILL.md`](./SKILL.md) for the step-by-step agent deal-structuring protocol.
