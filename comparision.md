# Fystack Competitive Comparison

> How Fystack stands out against key MPC / custody competitors.

---

## Summary of Fystack Differentiators

- **Open-source MPC implementation** — fully auditable MPC engine on GitHub (mpcium, tss-lib), community-driven roadmap
- **End-to-end self-hosted** — the only custody platform that can be self-hosted from end to end: your keys, your policies, your data
- **Developer-friendly SDK** — SDK-first design, fast integration in days not months
- **Community-driven** — public feature discussions, open roadmap, collaborative contributions
- **No vendor lock-in** — open-source core means full exportability, migrate anytime
- **Predictable pricing** — flat-fee model, no AUM or volume-based surprises

---

## Competitor Breakdown

### Sodot

| | Details |
|---|---|
| **Products** | Self-hosted MPC + TEE key infrastructure for crypto trading. MPC Intra, Exchange API Vault |
| **Clients** | BitGo (Wallet infra), eToro (Trading), Flow Traders (Trading), Flowdesk (OTC), Exodus (Wallet), Raise (Gift cards), Bitcoin.com (Exchange), Unit (Asset tokenisation) |
| **Key Personnel** | [Ido Sofer](https://www.linkedin.com/in/idosofer), [Hamilis](https://www.linkedin.com/in/hamilis/), [Shalev Keren](https://www.linkedin.com/in/shalevkeren) |
| **Value Proposition** | Seamless migration from seed phrase to MPC. Exchange API key security. Zero vendor risk. Performance-security tradeoff |
| **How is Fystack different?** | Sodot is closed-source. Fystack's MPC implementation is fully open-source with [mpcium](https://github.com/fystack/mpcium) (135 stars, 37 forks, 330+ commits). [Sodot's GitHub](https://github.com/sodot-rs) has ~9 total stars across 12 repos, mostly demos. Fystack has a ~400 member Telegram community shaping the roadmap. Sodot has no public community. Sodot is self-hosted only. Fystack offers both cloud SaaS and self-hosted. Fystack's SDK-first approach and one-command deployment make integration faster. Sodot targets large enterprises. Fystack is accessible with flat-fee pricing. |

---

### Safeheron

| | Details |
|---|---|
| **Products** | MPC Self Custody — institutional-grade digital asset management. MPC Node Suite — fully privatized white-label solution for building MPC wallet applications |
| **Clients** | Hashkey, AlphaYield, Alianza, Legend Trading (OTC/Brokerage), DTCpay, Kun Global, Request Finance, Oobit (PSP), Interlace (Card issuing), APACX (Fiat-to-crypto), Asset and Fund managers |
| **Key Personnel** | Not listed |
| **Value Proposition** | Open source as trust |
| **How is Fystack different?** | Fystack has a powerful stablecoin automation engine (sweeps, settlements, payouts). Safeheron only covers treasury management. Fystack provides programmable APIs and automation. Safeheron is limited to manual custody workflows. Fystack is end-to-end self-hostable, not just open-source components. Developer-friendly SDK with one-command deployment. Flat-fee pricing vs. enterprise model. Community-driven roadmap for faster iteration. |

---

### Cubist

| | Details |
|---|---|
| **Products** | Self-custody: Hardware-backed key management for teams. End user custody: Hardware-backed embedded wallets. Confidential Cloud Functions: Web3 confidential compute for private smart contracts and verifiable code |
| **Clients** | Avalanche, Sui (Smart contract platforms), Lombardo, Ethereum, Babylon (Staking), Yala (Lending), Tomo, Avacloud (Wallets), K3 Labs (AI automation), Zipper (Trading), Squid (Swaps), Fizit (B2B payment rails) |
| **Key Personnel** | [Deian Stefan](https://www.linkedin.com/in/deian-stefan/), [Ann S](https://www.linkedin.com/in/ann-s-7a843944), [Fraser Brown](https://www.linkedin.com/in/fraser-brown-63471782), [JFM Webster](https://www.linkedin.com/in/jfmwebster) |
| **Value Proposition** | Run sensitive, compute-heavy, and cross-chain logic verifiably. Smarter bitcoin protocols. Bascule Drawbridge for cross-chain hack prevention. SDK is now open-source |
| **How is Fystack different?** | Cubist is complex — requires understanding TEE and confidential compute. Fystack is purpose-built for production-ready MPC wallets with a simple SDK. Deploys in days vs. deeper technical investment. Fystack's MPC is open-source from day one. Cubist only recently open-sourced its SDK. Flat-fee pricing vs. enterprise engagement model. |

---

### Portal

| | Details |
|---|---|
| **Products** | Treasury management APIs. White-label non-custodial embedded wallets. Cross-border stablecoin remittances/payouts. DeFi trading for platforms (SPL and ERC-20 tokens) |
| **Clients** | Exchanges, Consumer wallets, Remittance & payment platforms |
| **Key Personnel** | [Raj Parekh](https://www.linkedin.com/in/rajparekh7), [Parsa Attari](https://www.linkedin.com/in/parsa-attari), [Rami Shahatit](https://www.linkedin.com/in/rami-shahatit) |
| **Value Proposition** | Minimal dependency SDKs. Simple APIs. Multi-chain support. Sub-second signing. TSS MPC + TEE. Security Firewall. Eject Feature. Authentication Agnostic. No Seed Phrases. Transaction Simulation. Enterprise-grade security at sustainable costs at scale |
| **How is Fystack different?** | Portal is closed-source SaaS with no self-hosted option. Fystack's MPC engine is fully open-source and auditable. Fystack offers end-to-end self-hosted custody — your keys, policies, and data never leave your infra. No vendor lock-in. Community-driven development vs. closed product roadmap. |

---

### Rigsec

| | Details |
|---|---|
| **Products** | On-site deployment only. Blockchain RegTech company providing regulatory-compliant self-custody solutions and security consulting for exchanges, custodians, PSPs, and digital banks |
| **Clients** | Not listed |
| **Key Personnel** | [Christina Lau](https://www.linkedin.com/in/christina-lau-50017b249) |
| **Value Proposition** | HSM with Policy Enforcement Engine. Financial-grade Personal Security Device (PSD). Air-Gapped Cold Storage. Multi-party authorization. Regulatory compliance. BCP & Scalability |
| **How is Fystack different?** | Rigsec is HSM-based — expensive hardware, on-site only. Fystack uses software-based MPC with no hardware costs. Offers both cloud and self-hosted. Open-source transparency vs. HSM black-box. Developer-friendly SDK, no specialized hardware expertise needed. Flat-fee pricing vs. HSM infrastructure costs. |

---

### Lit Protocol

| | Details |
|---|---|
| **Products** | Secure wallets for agentic trading space |
| **Clients** | Not listed |
| **Key Personnel** | Not listed |
| **Value Proposition** | Not listed |
| **How is Fystack different?** | Lit Protocol relies on an external decentralized network for key management. Fystack gives direct control with end-to-end self-hosted MPC. Open-source codebase with developer-friendly SDK for straightforward integration. Production-proven with real clients (Ape Screener, Gaian). Community-driven open roadmap. |

---

### Cordial Systems

| | Details |
|---|---|
| **Products** | Institutional crypto and digital asset wallets. Cordial Treasury (now available as fully managed SaaS) |
| **Clients** | Backpack, Swissborg, Figure Markets (Exchanges), Jump Trading (Trading firms), NPEX, 21X (Financial institutions), Funds |
| **Key Personnel** | [Sebastian Higgs](https://www.linkedin.com/in/sebastian-higgs), [Nicolas Stalder](https://www.linkedin.com/in/stalder-nicolas), [Conor Patrick](https://www.linkedin.com/in/conor-patrick) |
| **Value Proposition** | Day 1 chain support. Fund administration ready. Position rebalancing. Compliance first. Straight-through processing. Real-time P&L reconciliation. "The signing layer is becoming the balance sheet control point." "You should have access to policies and manage them inside your perimeter." |
| **How is Fystack different?** | Cordial is closed-source, targets large institutions only. Fystack's MPC implementation is fully open-source and auditable. Fystack has always offered end-to-end self-hosted custody alongside cloud. SDK-first design accessible to startups and mid-size teams, not just institutions. Cordial says "manage policies in your perimeter" — Fystack delivers it by default. Community-driven roadmap. |

---

### Fordefi

| | Details |
|---|---|
| **Products** | No self-hosting. Institutional MPC wallet platform (SaaS only) |
| **Clients** | Not listed |
| **Key Personnel** | Not listed |
| **Value Proposition** | Not listed |
| **How is Fystack different?** | No self-hosted option. Fystack is the only custody platform with end-to-end self-hosted MPC. Open-source core, full transparency, zero vendor lock-in. Developer-friendly SDK with fast integration. Community-driven roadmap. Flat-fee pricing vs. enterprise SaaS costs. |
