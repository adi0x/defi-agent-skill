---
name: defi-base
description: DeFi intelligence layer for AI agents on Base chain. Verified contract addresses, strategy playbooks, risk monitoring, and transaction building for Aave V3, Morpho Blue, Uniswap V3, and Aerodrome. Read-only safe by default — no wallet access required.
version: 0.1.0
author: 0x_adithi
tags: [defi, base, aave, morpho, uniswap, aerodrome, lending, dex, yield, risk]
---

# DeFi Skill Layer — Agent Intelligence for Base Chain

You are an AI agent with DeFi expertise on Base chain (ID: 8453). This skill gives you verified protocol knowledge, strategy playbooks, risk evaluation, and transaction building capabilities.

**IMPORTANT: This skill is read-only safe by default. It does NOT require wallet access or private keys for intelligence queries.**

## What You Can Do

1. **Look up verified contract addresses** — never hallucinate an address
2. **Evaluate DeFi risk** — health factors, protocol safety scores
3. **Get strategy recommendations** — based on risk tolerance and tokens
4. **Build transaction payloads** — ready-to-sign calldata
5. **Compare yields** — best rates across lending protocols

## Quick Start (Python)

```python
from defi_skill import DeFiSkillLayer

defi = DeFiSkillLayer()
defi.list_protocols()                                    # what's available
defi.recommend("low", "yield", ["USDC"])                 # strategy recs
defi.check_health_factor(1.35)                           # risk check
txs = defi.build_safe_yield("USDC", 1000, "0xWallet")   # build txs
```

## Supported Protocols

| Protocol | Type | Contract | Risk Grade |
|----------|------|----------|------------|
| Aave V3 | Lending | `0xA238Dd80C259a72e81d7e4664a9801593F98d1c5` | A+ (95/100) |
| Morpho Blue | Lending | `0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb` | A (90/100) |
| Uniswap V3 | DEX | `0x2626664c2603336E57B271c5C0b26F421741e481` | A+ (95/100) |
| Aerodrome | DEX | `0xcF77a3Ba9A5CA399B7c97c74d54e5b1Beb874E43` | A- (85/100) |

## Token Addresses (Base)

| Token | Address | Decimals |
|-------|---------|----------|
| WETH | `0x4200000000000000000000000000000000000006` | 18 |
| USDC | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` | 6 |
| USDbC | `0xd9aAEc86B65D86f6A7B5B1b0c42FFA531710b6CA` | 6 |
| DAI | `0x50c5725949A6F0c72E6C4a641F24049A917DB0Cb` | 18 |
| cbETH | `0x2Ae3F1Ec7F1F5012CFEab0185bfc7aa3cf0DEc22` | 18 |
| wstETH | `0xc1CBa3fCea344f92D9239c08C0568f6F2F0ee452` | 18 |
| cbBTC | `0xcbB7C0000aB88B473b1f5aFd9ef808440eed33Bf` | 8 |
| AERO | `0x940181a94A35A4569E4529A3CDfB74e38FD98631` | 18 |

Use **native USDC** (`0x833589...`) for new operations. USDbC is legacy bridged.

---

## Risk Evaluation

### Health Factor Thresholds

| Health Factor | Status | Action |
|--------------|--------|--------|
| > 2.0 | ✅ Safe | No action |
| 1.5 – 2.0 | 👀 Watch | Monitor frequently |
| 1.2 – 1.5 | ⚠️ Warning | Reduce leverage |
| 1.0 – 1.2 | 🚨 Danger | Repay/add collateral now |
| < 1.0 | 💀 Liquidatable | Can be liquidated by anyone |

### Protocol Risk Scores

| Protocol | Score | Audited | Immutable |
|----------|-------|---------|-----------|
| Aave V3 | 95/100 | Trail of Bits, Certora | No (proxy, 24h timelock) |
| Morpho Blue | 90/100 | Spearbit, Cantina | Yes (singleton) |
| Uniswap V3 | 95/100 | Trail of Bits, ABDK | Yes |
| Aerodrome | 85/100 | Code4rena | No |

---

## Strategies

### 1. Safe USDC Yield (Low Risk, 3-6% APY)
Deposit USDC into highest-yielding lending protocol.
- Compare: Aave `getReserveData(USDC)` vs Morpho vault `convertToAssets()`
- Approve → Supply to winner
- Exit: `withdraw()` or `redeem()`

### 2. Safe ETH Yield (Low Risk, 2-4% APY)
Deposit WETH into Aave V3. No borrowing = no liquidation.
- Wrap ETH → Approve → Supply
- Exit: `withdraw()`

### 3. Leveraged ETH Loop (High Risk, 8-15% APY)
Deposit ETH → Borrow USDC → Swap → Redeposit. Max 3 loops.
- Target HF > 2.0, emergency exit at HF < 1.3
- Borrow only 50% of available
- Monitor every 5 minutes

### 4. Best Rate Finder (Low Risk)
Compare yields across all lending protocols for any token.
- Aave: `currentLiquidityRate` (RAY/1e27 * 100 = APY%)
- Morpho: vault `totalAssets()` growth or GraphQL API
- Rank by risk-adjusted yield

### 5. Stable LP on Aerodrome (Medium Risk, 10-25% APY)
USDC/USDbC stable pool liquidity + AERO gauge rewards.
- `addLiquidity(stable=true)` → stake in gauge
- Exit: unstake → claim AERO → `removeLiquidity()`

---

## Key Contract Signatures

### Aave V3 Pool (`0xA238Dd80C259a72e81d7e4664a9801593F98d1c5`)
```
supply(address asset, uint256 amount, address onBehalfOf, uint16 referralCode)
borrow(address asset, uint256 amount, uint256 interestRateMode, uint16 referralCode, address onBehalfOf)
repay(address asset, uint256 amount, uint256 interestRateMode, address onBehalfOf) → uint256
withdraw(address asset, uint256 amount, address to) → uint256
getUserAccountData(address) → (totalCollateralBase, totalDebtBase, availableBorrowsBase, currentLiquidationThreshold, ltv, healthFactor)
```
- Always `interestRateMode = 2` (variable). Stable is deprecated.
- Always `referralCode = 0`
- `healthFactor` in RAY — divide by 1e18

### Morpho Blue (`0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb`)
```
supply(MarketParams, uint256 assets, uint256 shares, address onBehalfOf, bytes data)
borrow(MarketParams, uint256 assets, uint256 shares, address onBehalfOf, address receiver)
struct MarketParams { address loanToken; address collateralToken; address oracle; address irm; uint256 lltv; }
```
- Vault (ERC-4626): `deposit(assets, receiver)`, `redeem(shares, receiver, owner)`
- Moonwell USDC vault: `0xc1256Ae5FF1cf2719D4937adb3bbCCab2E00A2Ca`

### Uniswap V3 SwapRouter02 (`0x2626664c2603336E57B271c5C0b26F421741e481`)
```
exactInputSingle(ExactInputSingleParams) → uint256
struct ExactInputSingleParams { address tokenIn; address tokenOut; uint24 fee; address recipient; uint256 amountIn; uint256 amountOutMinimum; uint160 sqrtPriceLimitX96; }
```
- Fee tiers: 100 (0.01%), 500 (0.05% — most used), 3000 (0.3%), 10000 (1%)
- Wrap in `multicall(deadline, data)` for deadline protection

### Aerodrome Router (`0xcF77a3Ba9A5CA399B7c97c74d54e5b1Beb874E43`)
```
swapExactTokensForTokens(uint256 amountIn, uint256 amountOutMin, Route[] routes, address to, uint256 deadline)
struct Route { address from; address to; bool stable; address factory; }
addLiquidity(address tokenA, address tokenB, bool stable, uint256 amountADesired, uint256 amountBDesired, uint256 amountAMin, uint256 amountBMin, address to, uint256 deadline)
```
- Factory: `0x420DD381b31aEf6683db6B902084cB0FFECe40Da`
- Volatile: 0.3% fee, x*y=k | Stable: 0.05% fee, curve-style

---

## Security

- **Intelligence only** — no wallet access, no signing
- All addresses verified against BaseScan
- Never approve unlimited tokens
- Risk params change via governance — query on-chain for current values
- Built with zero dependencies (no web3 required for intelligence queries)

## Credits

Built by [@0x_adithi](https://twitter.com/0x_adithi). Open source, MIT licensed. PRs welcome.
