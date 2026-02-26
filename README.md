# 🧠 DeFi Skill Layer for AI Agents

> The DeFi brain for autonomous AI agents on Base chain.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Chain: Base](https://img.shields.io/badge/Chain-Base-0052FF.svg)](https://base.org)
[![OpenClaw Compatible](https://img.shields.io/badge/OpenClaw-Compatible-green.svg)](https://github.com/openclaw)
[![Cost: $0](https://img.shields.io/badge/Infra_Cost-$0-brightgreen.svg)]()

---

## The Problem

Every DeFi AI product today (INFINIT, HeyAnon, Griffain, AskGina) is built for **humans to prompt**. None of them are built for **agents to operate autonomously**.

An AI agent can scrape the internet and call RPCs. But it doesn't *know* DeFi:
- It **hallucinates** contract addresses
- It **guesses** function signatures
- It doesn't understand **liquidation mechanics**
- It has no concept of **risk management**

## The Solution

A structured intelligence layer that gives any AI agent instant DeFi expertise on Base chain. No hallucinations. No guessing.

| Module | What It Provides |
|--------|-----------------|
| **Protocol Registry** | Verified addresses, ABIs, function signatures for Aave V3, Morpho Blue, Uniswap V3, Aerodrome |
| **Strategy Engine** | 5 pre-built playbooks — safe yield, leveraged looping, LP farming, rate comparison |
| **Risk Monitor** | Health factor evaluation, protocol risk scores (A+ to C), strategy risk assessment |
| **Transaction Builder** | Raw calldata payloads ready to sign — non-custodial, agent keeps its keys |

## Quick Start

```python
from defi_skill import DeFiSkillLayer

defi = DeFiSkillLayer()

# Discover protocols and strategies
defi.list_protocols()      # → Aave V3, Morpho Blue, Uniswap V3, Aerodrome
defi.list_strategies()     # → 5 strategies with risk levels and APY ranges

# Get personalized recommendations
defi.recommend("low", "yield", ["USDC"])  # → ranked strategies for conservative USDC holder

# Check risk
defi.check_health_factor(1.35)  # → WARNING: consider reducing leverage

# Build ready-to-sign transactions
txs = defi.build_safe_yield("USDC", 1000, "0xYourAgentWallet")
# → [approve_tx, supply_tx] — sign and broadcast
```

## Run the Demo

```bash
git clone https://github.com/YOUR_USERNAME/defi-skill-openclaw.git
cd defi-skill-openclaw
python3 demo/agent_demo.py
```

The demo simulates an autonomous agent that discovers protocols, evaluates risk, gets recommendations, and builds transactions — all without touching a wallet.

## Project Structure

```
defi-skill-openclaw/
├── SKILL.md                    # OpenClaw-compatible skill file (agent reads this)
├── README.md                   # You're here
├── LICENSE                     # MIT
├── .gitignore
├── defi_skill.py               # Main API — single import, all capabilities
├── protocols/
│   ├── __init__.py
│   └── registry.py             # Verified contracts, ABIs, tokens
├── strategies/
│   ├── __init__.py
│   └── engine.py               # Strategy definitions + recommendation engine
├── risk/
│   ├── __init__.py
│   └── monitor.py              # Health factors, risk scores, portfolio analysis
├── api/
│   ├── __init__.py
│   └── tx_builder.py           # Transaction payload construction
└── demo/
    └── agent_demo.py           # Working demo agent
```

## Supported Protocols

| Protocol | Type | Risk Grade | Contract |
|----------|------|------------|----------|
| **Aave V3** | Lending | A+ (95/100) | `0xA238Dd80C259a72e81d7e4664a9801593F98d1c5` |
| **Morpho Blue** | Lending | A (90/100) | `0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb` |
| **Uniswap V3** | DEX | A+ (95/100) | `0x2626664c2603336E57B271c5C0b26F421741e481` |
| **Aerodrome** | DEX | A- (85/100) | `0xcF77a3Ba9A5CA399B7c97c74d54e5b1Beb874E43` |

## Available Strategies

| Strategy | Risk | APY | Description |
|----------|------|-----|-------------|
| Safe USDC Yield | Low | 3-6% | Best lending rate across protocols |
| Safe ETH Yield | Low | 2-4% | Aave supply, no leverage |
| Leveraged ETH Loop | High | 8-15% | Recursive deposit-borrow on Aave + Uniswap |
| Best Rate Finder | Low | Varies | Cross-protocol rate comparison |
| Stable LP (Aerodrome) | Medium | 10-25% | USDC/USDbC stable pool + AERO rewards |

## Security Design

- **Read-only by default** — intelligence queries need no wallet access
- **Non-custodial** — transaction builder outputs calldata, never touches keys
- **Verified addresses** — every contract address checked against BaseScan
- **Zero dependencies** — no web3 library needed for intelligence layer
- **Open source** — fully auditable, no obfuscated code
- **No malware** — built as a response to the OpenClaw malware crisis

## Use With Any Agent Framework

This skill is framework-agnostic. Works with:

- **OpenClaw** — Drop `SKILL.md` into `~/clawd/skills/defi-base/`
- **Mogra** — Agent reads SKILL.md + imports Python modules
- **Coinbase AgentKit** — Use registry + tx_builder as data layer
- **Custom agents** — Import `DeFiSkillLayer` class directly

## Infrastructure Cost

**$0.** Uses free public RPCs. No API keys. No database. No hosting needed.

## Roadmap

- [ ] Live on-chain reads via RPC (real-time rates, health factors)
- [ ] REST API wrapper (deploy on Vercel/Railway free tier)
- [ ] More protocols (Fluid, Compound, Pendle)
- [ ] More chains (Ethereum mainnet, Arbitrum)
- [ ] Auto-deleverage transaction sequences
- [ ] Morpho GraphQL integration for vault APYs

## Contributing

PRs welcome. If you add a new protocol:
1. Add to `protocols/registry.py` with verified addresses
2. Add strategies to `strategies/engine.py`
3. Add risk scores to `risk/monitor.py`
4. Test with `demo/agent_demo.py`

## License

MIT — do whatever you want with it.

---

Built by [@0x_adithi](https://twitter.com/0x_adithi)
