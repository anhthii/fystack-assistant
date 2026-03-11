# Fystack Prospect Qualification Framework

> Use this framework to quickly assess whether a prospect is worth pursuing. The goal is to spend time on deals that will close, not chase dead ends.

---

## Qualification Questions

### 1. Budget & Decision Authority

- **"Who on your team owns the wallet/custody infrastructure decision?"**
  If they can't name someone, you're talking to the wrong person.

- **"Do you have budget allocated for custody/wallet infra, or would this need approval?"**
  Separates buyers from browsers.

- **"Are you currently paying for a custody solution (Fireblocks, BitGo, etc.), or handling it in-house?"**
  If they're already paying a competitor, there's real budget. If in-house, quantify their pain.

### 2. Need & Urgency (Most Important)

- **"What's your current wallet/key management setup?"**
  "We don't have one yet" or "a dev wrote something custom" = hot lead.

- **"How many chains and tokens do you need to support?"**
  Multi-chain = strong fit for Fystack. Single-chain EVM-only = they might not need us.

- **"What's driving the timeline? Is there a launch date, regulatory deadline, or investor milestone?"**
  No deadline = no urgency = deal will stall.

- **"Have you ever had a security incident or near-miss with key management?"**
  Pain-driven buyers close fast.

### 3. Fit Qualification (Kill Bad Deals Early)

- **"Do you need self-hosted/on-prem, or is cloud OK?"**
  Determines which product to pitch and deal size.

- **"What's your transaction volume (daily/monthly)?"**
  Low volume = $99/mo tier, may not be worth chasing. High volume = Growth/Enterprise.

- **"Are you subject to any regulatory/compliance requirements?"**
  If yes, self-hosted + audit trails + FIPS = strong differentiator. Also signals enterprise budget.

- **"How many team members need access to the wallet system?"**
  Single dev = small deal. Multiple roles needing RBAC = bigger deal.

### 4. The Disqualifier (Saves You the Most Time)

- **"If we showed you this works in a 15-min demo, what would need to happen for you to start using it this month?"**
  Forces them to reveal blockers (no budget, need board approval, just researching for Q3, etc.). If the answer is vague, deprioritize.

---

## Qualification Scoring

| Signal | Score | Action |
|--------|-------|--------|
| Has budget + deadline + named decision-maker | **Hot** | Push for demo this week |
| Currently using a competitor and unhappy | **Hot** | Offer migration support |
| Building in-house and struggling | **Hot** | Show build-vs-buy math |
| Exploring options, no deadline | **Warm** | Nurture, check in monthly |
| "Just researching" / no budget / no authority | **Cold** | Send docs, move on |

---

## Closing Tips

### 1. Lead with a Live Demo, Not Slides

The product deploys in days — show it. Spin up a wallet, sign a transaction, show the dashboard. MPC is abstract; make it tangible.

### 2. Use the Build vs. Buy Math Aggressively

> "2-3 senior engineers x 6 months = $30-50K minimum. We're $299/mo. That's a 10x savings on day one."

Put this in a one-page comparison sheet and share it in every deal.

### 3. Create Urgency with Time-Bound Offers

- "Free pilot for 30 days, we'll help you integrate"
- "Lock in annual pricing before next quarter's rate increase"
- For startups: "First 6 months free if you do a case study with us"

### 4. Get Them to a POC Fast

The free/starter tier is the biggest weapon. Don't sell — get them using it. Once their code depends on the SDK, switching cost does the closing for you.

### 5. Use Social Proof Relentlessly

Name-drop Ape Screener, Gaian, SuperTeam VN. Get a 2-sentence testimonial quote from each client.

### 6. Handle "We'll Build In-House" with a Deadline Question

> "When do you need this live? If it's within 3 months, building in-house won't work. Let's get you live on Fystack now, and if you ever want to migrate, our open-source core means no vendor lock-in."

### 7. Multi-Thread the Deal

Don't rely on one champion. Get introduced to:
- **CTO / Tech Lead** — evaluates the tech
- **CEO / Founder** — approves the spend
- **Security Person** — validates the approach

### 8. Set a Clear Next Step on Every Call

Never end with "let me know." Always end with:

> "Let's schedule a 30-min technical deep-dive with your dev team on Thursday. I'll send a calendar invite now."

---

## Call Structure

Don't fire off 10 questions like an interrogation. You only need 3-4 questions max per call. The rest comes out naturally from their answers.

### Call 1: Discovery + Demo (with the tech person)

1. **Small talk / context** — *"I saw you guys are doing X, really cool. We work with similar companies like Ape Screener."*
2. **One broad opener** — *"How are you handling custody/wallet management today?"* — then shut up and listen.
3. **Follow the thread** — based on what they say, pick one follow-up:
   - If they mention pain → *"What's been the biggest headache with that?"*
   - If they mention a competitor → *"What's working and what's not?"*
   - If they mention building in-house → *"How long has that taken so far?"*
4. **The disqualifier (before the demo)** — *"If this looks like a fit, what would need to happen on your side to get started?"*
   - If they say CEO approval → arm them with materials or offer a short exec call
   - If they say "nothing, we just need to see it work" → great, demo and push for pilot
   - If they say "just exploring, nothing until Q4" → cut demo short, send docs, move on
5. **Demo** — tailored to what they just told you
6. **Close on their own words** — *"You said you'd need X — want me to help set that up?"*

### Call 2: Short Executive Call (only if needed)

- 15 minutes max, no technical demo
- Business value only: cost savings, risk, speed, who else uses us
- CEO says yes or no

If the CEO is too busy for even 15 minutes:
- **The deal isn't their priority** — arm your champion with a one-pager, ROI doc, case study
- **Or the champion can decide alone** — ask directly: *"Can you move forward without CEO sign-off if the numbers work?"*

---

## Handling Security & Source Code Questions

> When a prospect asks about security audits or wants to review source code, that's a **buying signal**. Browsers don't ask these questions. But protect your time — free advice before the sale, deep access after commitment.

### What You Give Freely (before any commitment)

- Open-source repo — it's already public, no risk
- High-level architecture overview — how MPC works, how keys are distributed
- A standard demo
- One-pager on security approach (TSS, Nitro Enclaves, FIPS 140-3, DEK/KEK)

### "Can we see the source code?"

> *"Absolutely. Our core MPC engine is fully open source — github.com/fystack/mpcium. Your team can review it right now. That's why we open-sourced it — we want you to verify, not just trust us."*

This kills the objection instantly. Fireblocks and BitGo can't say this.

### "Do you have a security audit?"

**If you have one:** Share the report, offer to walk their security team through it.

**If you don't have one yet:**

> *"We haven't done a formal third-party audit yet — we're transparent about that. But here's what we have:"*
> 1. *"Open-source code — your team can audit it themselves today"*
> 2. *"TSS-lib for threshold signatures — industry standard"*
> 3. *"AWS Nitro Enclave support — hardware-level isolation"*
> 4. *"FIPS 140-3 Level 3 ready architecture"*
> 5. *"DEK/KEK encryption, RBAC, immutable audit trails"*
>
> *"A formal audit is on our roadmap. But open-source + your own review is stronger than a paid audit from a firm you've never heard of."*

### "We need an audit before we can proceed"

Figure out if it's real or a stall:

> *"Totally understand. Is this a compliance requirement, or would your team reviewing the open-source code work?"*

- **Compliance requirement** (regulated exchange, enterprise) — real blocker. Offer to fast-track an audit or do a joint review. These deals are bigger, worth the investment.
- **Just wants assurance** — a code walkthrough usually satisfies this.

### What Requires Commitment First (deep architecture review, CTO time)

Before doing a deep technical session, get one of these:

- **Pilot agreement:** *"We do full architecture walkthroughs as part of pilot onboarding. Want to start a 30-day pilot? We'll do the deep dive in week one."*
- **Signed NDA + pilot:** *"We can do a full code walkthrough with your security team once we have an NDA and pilot agreement in place. That way both sides are invested."*
- **Paid evaluation (for bigger deals):** *"For a full security review, we offer a paid evaluation engagement. That fee gets credited to your first-year contract if you move forward."*

### Spotting Tire-Kickers vs Real Buyers

| Real Buyer | Tire-Kicker |
|---|---|
| Asks specific questions about **their** use case | Asks broad generic architecture questions |
| Wants to involve their team | Just one person asking everything |
| Has a timeline | *"No rush, just evaluating"* |
| Willing to sign an NDA | Avoids any commitment |
| Asks about pricing and integration | Only asks about how things work internally |

### If You Suspect They're Extracting Knowledge

> *"These are great questions. To go deeper, it makes sense to formalize this — either through a pilot or a paid technical evaluation. That way we can dedicate proper engineering time to your team. What works better for you?"*

Polite but firm. Free conversations have a limit — the next level costs something.

### The Power Move

> *"Have your best engineer spend an hour on our GitHub. If they find anything concerning, I want to know. If they don't, let's move forward with a pilot."*

Shows confidence and turns their objection into a commitment device.

---

*Keep this document updated as you learn what questions and tactics work best in real conversations.*
