# MPC Custody Solution Proposal

**Prepared for:** National Health (HK) Limited
**Prepared by:** Mpcium
**Date:** January 2026
**Valid until:** February 2026

---

## Executive Summary

This proposal outlines a secure, enterprise-grade Multi-Party Computation (MPC) custody solution tailored for National Health (HK) Limited. Our solution eliminates single points of failure in digital asset management through distributed key control across three independent parties.

**Total Investment:** $19,000 - $21,000
**Timeline:** 8 weeks
**Target Launch:** Q2 2026

---

## The Challenge

### Why Traditional Custody Falls Short

| Challenge | Risk |
|-----------|------|
| Single point of failure | One compromised key = total loss |
| Centralized trust | Insider threat, regulatory seizure |
| Cross-border complexity | Regulations require local control |
| Scalability | Hardware wallets don't scale for enterprise |

**You need:** Distributed key control with no single party holding complete keys.

---

## Our Solution

### 3-Party MPC Architecture

- **No single point of compromise** - Keys split across 3 independent nodes
- **Regulatory compliant** - Trusted party node satisfies local requirements
- **User sovereignty** - End users hold their key share on device
- **Enterprise security** - AES-256, mTLS, HMAC signing throughout

> "Sign transactions without ever reconstructing the full private key"

---

## Architecture Overview

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│    Mpcium0      │     │    Mpcium1      │     │    Mpcium2      │
│  Platform Node  │◄───►│ Trusted Party   │◄───►│   User Node     │
│   (Your VPC)    │     │    (3rd Party)  │     │   (Mobile)      │
└─────────────────┘     └─────────────────┘     └─────────────────┘
        │                       │                       │
        └───────────────┬───────────────────────────────┘
                        ▼
                 ┌─────────────┐
                 │ Coordinator │
                 │  + Gateway  │
                 └─────────────┘
```

### Security Layers

- mTLS (Mutual TLS)
- HMAC-based request signing
- AES-256 encryption with KMS
- TLS messaging layer

---

## Project Phases

### Phase 1: Core Infrastructure

**Core MPC + Coordinator + Relayer**

| Item | Description |
|------|-------------|
| Mpcium0 | Platform node with standard PostgreSQL |
| Mpcium1 | Trusted party node setup |
| Coordinator | Message routing between MPC nodes |
| Relayer | Communication bridge for user nodes |
| NATs Layer | Resilient messaging infrastructure |

**Deliverables:**
- MPC key generation (keygen ceremony)
- Basic signing flow (2-of-3 threshold)
- Standard encrypted storage
- Internal API endpoints

**Timeline:** 4 weeks
**Investment:** $7,000

---

### Phase 2: User Integration + Recovery

**User Integration + Key Recovery**

| Item | Description |
|------|-------------|
| Mpcium2 | User node SDK/integration |
| Mobile keyshare | Secure key storage on user device |
| Key recovery | Backup & restore flow for lost devices |
| User authentication | mTLS + HMAC request signing |

**Deliverables:**
- User-facing SDK (iOS/Android ready)
- Key backup encryption & storage
- Recovery ceremony process
- End-to-end signing from user device

**Timeline:** 3 weeks
**Investment:** $8,000

---

### Phase 2 Add-on (Optional): Tencent Cloud Integration

**Tencent Cloud Integration**

| Item | Description |
|------|-------------|
| TcaplusDB | Tencent's distributed NoSQL database |
| Tencent KMS | Key Management Service integration |
| Migration | Data migration from PostgreSQL |

**Why choose this add-on:**
- Native Tencent Cloud ecosystem compatibility
- Enterprise-grade KMS with China compliance
- Better performance for China-based infrastructure
- Simplified ops if already on Tencent Cloud

**Timeline:** +1 week (parallel with Phase 2)
**Investment:** +$2,000

---

### Phase 3: Deployment & Handover

**Production Deployment + Handover**

| Item | Description |
|------|-------------|
| K8s deployment | Production cluster setup |
| Documentation | Technical docs + runbooks |
| Training | Team training session (2-3 hours) |
| Go-live support | Launch week support |

**Deliverables:**
- Production environment deployed
- Monitoring & alerting setup
- Operations documentation
- Knowledge transfer complete

**Timeline:** 1 week
**Investment:** $4,000

---

## Timeline Overview

### Base Package (8 weeks)

```
Week 1    Week 2    Week 3    Week 4    Week 5    Week 6    Week 7    Week 8
│─────────────────────────────│───────────────────────│─────────│
        PHASE 1                       PHASE 2           PHASE 3
   Core + Coordinator            User + Recovery       Deploy
        $7,000                        $8,000           $4,000
```

### With Tencent Integration (8 weeks)

```
Week 1    Week 2    Week 3    Week 4    Week 5    Week 6    Week 7    Week 8
│─────────────────────────────│───────────────────────│─────────│
        PHASE 1                       PHASE 2           PHASE 3
   Core + Coordinator            User + Recovery       Deploy
        $7,000                        $8,000           $4,000
                                 ┌─────────────┐
                                 │Tencent Cloud│ (optional)
                                 │   +$2,000   │
                                 └─────────────┘
```

---

## Investment Summary

### Base Package

| Phase | Scope | Timeline | Price |
|-------|-------|----------|-------|
| Phase 1 | Core MPC + Coordinator + Relayer | 4 weeks | $7,000 |
| Phase 2 | User Integration + Key Recovery | 3 weeks | $8,000 |
| Phase 3 | Deployment + Handover | 1 week | $4,000 |
| **Total** | | **8 weeks** | **$19,000** |

### Optional Add-on

| Add-on | Scope | Price |
|--------|-------|-------|
| Tencent Cloud | KMS + TcaplusDB Integration | +$2,000 |

### Ongoing Maintenance

**$500/month** includes:
- Security patches & updates
- Bug fixes
- Technical support (business hours)
- Quarterly review calls

---

## Package Options

| Package | What's Included | Total |
|---------|-----------------|-------|
| **Standard** | Phase 1 + 2 + 3 | $19,000 |
| **Tencent Cloud** | Standard + Tencent Integration | $21,000 |

**Both packages include:**
- Full source code handover
- Documentation
- Training session
- 1 week go-live support

---

## Payment Schedule

### Standard Package ($19,000)

| Milestone | Payment |
|-----------|---------|
| Project kickoff | $3,500 |
| Phase 1 complete | $3,500 |
| Phase 2 start | $4,000 |
| Phase 2 complete | $4,000 |
| Phase 3 complete | $4,000 |

### With Tencent Add-on (+$2,000)

| Milestone | Payment |
|-----------|---------|
| Phase 2 start | +$1,000 |
| Phase 2 complete | +$1,000 |

---

## First Year Total Cost

| Item | Base | With Tencent |
|------|------|--------------|
| One-time development | $19,000 | $21,000 |
| Monthly maintenance (x12) | $6,000 | $6,000 |
| **First year total** | **$25,000** | **$27,000** |

---

## Why Partner With Us

- **MPC expertise** - Purpose-built mpcium platform
- **Asia-based** - Same timezone, understand regional requirements
- **Proven architecture** - Battle-tested security patterns
- **Flexible engagement** - Phased approach, pay as you go
- **Long-term partner** - Ongoing maintenance & support

---

## Next Steps

1. **Sign-off on scope** - Confirm requirements
2. **Contract signing** - SOW + MSA
3. **Kickoff payment** - $3,500
4. **Project kickoff** - Week of [DATE]

**Q2 Launch Ready**

---

## Contact

For questions or to proceed with this proposal, please contact:

**Mpcium Team**
[Contact details]

---

*This proposal is confidential and intended solely for National Health (HK) Limited.*
