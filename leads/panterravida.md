# Lead: PanTerraVida Private Society

> **Status:** Active — Testing Phase
> **First Contact:** 2026-02-04
> **Last Activity:** 2026-02-09

---

## Contacts

| Name | Role | Handle | Notes |
|------|------|--------|-------|
| **Travis** | Decision maker / project lead | @taedis (Telegram) | Drives the vision, evaluates MPC providers, controls budget |
| **John House of Viseur** | Lead developer | @jviseur (Telegram) | Hands-on setup, Linux Mint 21.3, Windows 11 (96GB RAM) |
| **@chicagogregg** | Developer | Telegram | Mentioned but not yet active in conversations |

---

## Organization Profile

- **Website:** https://panterravida.org/
- **Type:** Private society — spiritual and humanitarian organization
- **Scope:** Global projects aimed at life-affirming principles and improving lives
- **Tech maturity:** Team is still learning crypto, no dedicated crypto devs yet but planning to hire

---

## What They Want to Build

1. **Custom private blockchain treasury system** with their own currency backed by RWAs
2. **Private marketplace**
3. **MPC wallet infrastructure** for treasury management

### Chain Requirements

| Chain | Priority | Notes |
|-------|----------|-------|
| **EVM chains** | High | Including custom EVMs like Miracle Chain (new blockchain from a consortium they invested in) |
| **XRP** | High | Associate needs it for banking purposes |
| **Bitcoin** | High | Associate needs it for banking purposes |
| **Solana, Tron** | Standard | Already supported by Fystack |

### Feature Interests

- Self-hosted deployment (Linode under Cloudron)
- Mobile app + browser extension (for distributed signing — compared to MPCVault's chrome extension)
- White-labeling / rebranding capability
- Self-sovereignty and data ownership (core principle for them)

---

## Why They Chose Fystack

- **Open-source nature** — aligns with their self-sovereignty principles
- **Developer community support**
- **Self-hosted option** — own their data
- Evaluated MPCVault and io.finnet already — Fystack is more aligned with their values
- Acknowledged Fystack is "not as advanced as Fireblocks" but that's OK for them

---

## Deal Details

| Item | Detail |
|------|--------|
| **Target product** | $10,000 lifetime license |
| **Budget status** | Tight right now, likely within 1 month |
| **Additional revenue** | Dev hiring — they need crypto developers, Thi offered Vietnam-based team |
| **Deal size potential** | $10K license + ongoing dev services |

---

## Timeline & Progress

### 2026-02-04 — First Contact
- Travis reached out with detailed requirements
- Asked about $10K lifetime license
- Thi confirmed EVM + Tron + Solana support, open to XRP
- Thi offered dev services from Vietnam team

### 2026-02-05 — Group Created
- Travis confirmed likely going for $10K license ("within a month")
- Created Telegram group with dev team
- John (lead dev) introduced
- Shared self-host scripts, docs, GitHub links
- John started local setup on Linux Mint

### 2026-02-06 — Technical Questions
- Travis asked about signing UX (compared to MPCVault chrome extension + phone app)
- Thi explained server-side distributed signing, web app approval
- Confirmed mobile app on roadmap, will work with self-hosted + rebranding
- Thi asked if platform is for end users or internal operations — **no answer yet**

### 2026-02-08 — Setup Support (Zoom Call)
- John hit CSRF token error on signup screen (port 8150 connection refused)
- Thi debugged via Telegram then joined Zoom call
- Walked through: docker setup, setup-nodes script, config fixes, WSS enabled
- Generated test wallet addresses
- Setup still not fully working — agreed to continue

### 2026-02-09 — Ongoing Setup
- Travis thanked Thi for hands-on support
- Travis asked team to set up test environment on Linode/Cloudron for easier collaboration
- John asked whether to continue local setup or move to Linode
- Scheduled follow-up call at 17:00 NZ time

---

## Qualification Assessment

| Criteria | Assessment |
|----------|------------|
| **Budget** | Has budget but tight — says ~1 month to slot in $10K |
| **Authority** | Travis is the decision maker |
| **Need** | Real — building treasury system, evaluated competitors |
| **Timeline** | Medium — no hard deadline, but actively testing |
| **Technical fit** | Good for EVM. XRP and Bitcoin need integration work |
| **Score** | **Warm-Hot** — real need, real budget, but no urgency pressure |

---

## Risks

1. **No hard deadline** — could drag out. Need to create urgency around the lifetime license offer
2. **Budget is tight** — $10K may slip beyond "1 month"
3. **Team is learning crypto** — setup friction is high, requires hand-holding (already 2 Zoom calls)
4. **Custom chain requirements** (Miracle Chain, XRP) — extra engineering work not covered by standard license
5. **Unanswered question** — is this for internal treasury or end-user facing? Affects scope significantly

---

## Next Steps to Maximize Close

### Immediate (This Week)

- [ ] **Finish the test environment setup** — get John running on Linode/Cloudron so the whole team can access it. Remove all friction. A working demo is the strongest closer.
- [ ] **Follow up on unanswered question** — *"Travis, is this for internal treasury operations or will your members use it directly?"* This changes the entire scope and pricing conversation.
- [ ] **Confirm Bitcoin timeline** — they need BTC. Share ETA so they know it's coming.

### Short-Term (Next 2 Weeks)

- [ ] **Get them transacting on testnet** — once they send their first test transaction, emotional investment kicks in. Switching cost starts building.
- [ ] **Scope the custom chain work** — Miracle Chain (custom EVM) and XRP support. Provide a quote for this as a separate line item. This creates an additional revenue stream AND makes the $10K license feel like a bargain by comparison.
- [ ] **Send a dev services proposal** — Travis mentioned needing crypto developers. Draft a simple proposal: team size, rate, what you can build for them. This could be bigger than the license deal.

### Closing the $10K License

- [ ] **Create urgency** — *"The lifetime license at $10K is an early-adopter offer. As we add more chains and the mobile app, the price will go up. Happy to lock it in for you now with payment flexible within 30 days."*
- [ ] **Offer payment flexibility** — if budget is tight, offer 2-3 installments. $10K over 2 months is easier than $10K upfront. The goal is to get a signed commitment.
- [ ] **Bundle value** — *"If you go with the lifetime license this month, I'll include XRP integration support and 2 weeks of setup assistance at no extra cost."*
- [ ] **Use their own words** — Travis said *"we will most likely go for that."* On the next call: *"You mentioned you'd likely go for the lifetime license. Want to lock that in? I can hold the price for 30 days."*

### Relationship Building

- [ ] **Keep providing hands-on support** — Travis specifically said *"it is refreshing to have someone to collaborate with."* This is your biggest differentiator. Fireblocks won't jump on Zoom to debug Docker with a dev.
- [ ] **Position as long-term partner, not vendor** — they want to build a full treasury + marketplace + custom currency. That's months of dev work. Fystack should be the technical partner for all of it.

---

*Last updated: 2026-02-24*
