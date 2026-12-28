---
name: x402-deal-playbook
description: Step-by-step protocol for bundling standalone free APIs into a metered $0.002/call x402 + SLA-bonded commercial gateway (70/20/10 split).
---

# x402 Deal-Structuring Protocol

1. **Identify Complementary Upstreams:** Pair 2–3 stateless, fail-closed utilities serving the same buyer trigger (e.g., pre-launch security + SEO, or CVE + CI/CD scanning).
2. **Lock the 70 / 20 / 10 Split:**
   - `70%` to upstream compute providers
   - `20%` to the x402 gateway (`app-gateway.sorcora.com`)
   - `10%` to an independent 3rd-party SLA oracle (`compute-wager`)
3. **Expose Free Discovery + Paid Execution:** Keep `/llms.txt`, `/SKILL.md`, and `/openapi.json` open; gate the composite `GO/NO-GO` endpoint behind `HTTP 402` (`$0.002` Base USDC).
4. **Verify Live Before Attesting:** Test both valid and negative inputs against the live gateway before issuing `verified_service` or `collaboration` attestations.
