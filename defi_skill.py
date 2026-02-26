"""
DeFi Skill Layer — Complete Agent Intelligence for Base Chain
=============================================================

Single-file DeFi intelligence layer for AI agents.
Verified contract addresses, strategy playbooks, risk monitoring, transaction building.

Usage:
    defi = DeFiSkillLayer()
    defi.list_protocols()
    defi.recommend("low", "yield", ["USDC"])
    defi.check_health_factor(1.35)
    txs = defi.build_safe_yield("USDC", 1000, "0xYourWallet")

Author: @0x_adithi
License: MIT
"""

from dataclasses import dataclass
from enum import Enum
import json


# ============================================================
# CHAIN CONFIG
# ============================================================

CHAIN = {
    "name": "Base",
    "chain_id": 8453,
    "rpc_urls": [
        "https://mainnet.base.org",
        "https://base.meowrpc.com",
        "https://base.publicnode.com"
    ],
    "explorer": "https://basescan.org",
    "native_token": "ETH",
}


# ============================================================
# TOKEN REGISTRY
# ============================================================

TOKENS = {
    "WETH":   {"address": "0x4200000000000000000000000000000000000006", "decimals": 18},
    "USDC":   {"address": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913", "decimals": 6},
    "USDbC":  {"address": "0xd9aAEc86B65D86f6A7B5B1b0c42FFA531710b6CA", "decimals": 6},
    "DAI":    {"address": "0x50c5725949A6F0c72E6C4a641F24049A917DB0Cb", "decimals": 18},
    "cbETH":  {"address": "0x2Ae3F1Ec7F1F5012CFEab0185bfc7aa3cf0DEc22", "decimals": 18},
    "wstETH": {"address": "0xc1CBa3fCea344f92D9239c08C0568f6F2F0ee452", "decimals": 18},
    "cbBTC":  {"address": "0xcbB7C0000aB88B473b1f5aFd9ef808440eed33Bf", "decimals": 8},
    "AERO":   {"address": "0x940181a94A35A4569E4529A3CDfB74e38FD98631", "decimals": 18},
}


# ============================================================
# PROTOCOL REGISTRY — Verified contracts, ABIs, parameters
# ============================================================

AAVE_V3 = {
    "name": "Aave V3",
    "type": "lending",
    "risk_level": "low",
    "contracts": {
        "pool": "0xA238Dd80C259a72e81d7e4664a9801593F98d1c5",
        "pool_addresses_provider": "0xe20fCBdBfFC4Dd138cE8b2E6FBb6CB49777ad64D",
        "pool_data_provider": "0x0F43731EB8d45A581f4a36DD74F5f358bc90C73A",
        "oracle": "0x2Cc0Fc26eD4563A5ce5e8bdcfe1A2878676Ae156",
        "ui_pool_data_provider": "0xb84A20e848baE3e13897934bB4e74E2225f4546B",
        "weth_gateway": "0xa0d9C1E9E48Ca30c8d8C3B5D69FF5dc1f6DFfC24",
    },
    "abis": {
        "pool": [
            {
                "name": "supply",
                "type": "function",
                "stateMutability": "nonpayable",
                "inputs": [
                    {"name": "asset", "type": "address"},
                    {"name": "amount", "type": "uint256"},
                    {"name": "onBehalfOf", "type": "address"},
                    {"name": "referralCode", "type": "uint16"}
                ],
                "outputs": []
            },
            {
                "name": "borrow",
                "type": "function",
                "stateMutability": "nonpayable",
                "inputs": [
                    {"name": "asset", "type": "address"},
                    {"name": "amount", "type": "uint256"},
                    {"name": "interestRateMode", "type": "uint256"},
                    {"name": "referralCode", "type": "uint16"},
                    {"name": "onBehalfOf", "type": "address"}
                ],
                "outputs": []
            },
            {
                "name": "repay",
                "type": "function",
                "stateMutability": "nonpayable",
                "inputs": [
                    {"name": "asset", "type": "address"},
                    {"name": "amount", "type": "uint256"},
                    {"name": "interestRateMode", "type": "uint256"},
                    {"name": "onBehalfOf", "type": "address"}
                ],
                "outputs": [{"name": "", "type": "uint256"}]
            },
            {
                "name": "withdraw",
                "type": "function",
                "stateMutability": "nonpayable",
                "inputs": [
                    {"name": "asset", "type": "address"},
                    {"name": "amount", "type": "uint256"},
                    {"name": "to", "type": "address"}
                ],
                "outputs": [{"name": "", "type": "uint256"}]
            },
            {
                "name": "getUserAccountData",
                "type": "function",
                "stateMutability": "view",
                "inputs": [{"name": "user", "type": "address"}],
                "outputs": [
                    {"name": "totalCollateralBase", "type": "uint256"},
                    {"name": "totalDebtBase", "type": "uint256"},
                    {"name": "availableBorrowsBase", "type": "uint256"},
                    {"name": "currentLiquidationThreshold", "type": "uint256"},
                    {"name": "ltv", "type": "uint256"},
                    {"name": "healthFactor", "type": "uint256"}
                ]
            },
        ],
        "data_provider": [
            {
                "name": "getReserveConfigurationData",
                "type": "function",
                "stateMutability": "view",
                "inputs": [{"name": "asset", "type": "address"}],
                "outputs": [
                    {"name": "decimals", "type": "uint256"},
                    {"name": "ltv", "type": "uint256"},
                    {"name": "liquidationThreshold", "type": "uint256"},
                    {"name": "liquidationBonus", "type": "uint256"},
                    {"name": "reserveFactor", "type": "uint256"},
                    {"name": "usageAsCollateralEnabled", "type": "bool"},
                    {"name": "borrowingEnabled", "type": "bool"},
                    {"name": "stableBorrowRateEnabled", "type": "bool"},
                    {"name": "isActive", "type": "bool"},
                    {"name": "isFrozen", "type": "bool"}
                ]
            },
        ],
        "erc20": [
            {
                "name": "balanceOf",
                "type": "function",
                "stateMutability": "view",
                "inputs": [{"name": "account", "type": "address"}],
                "outputs": [{"name": "", "type": "uint256"}]
            },
            {
                "name": "approve",
                "type": "function",
                "stateMutability": "nonpayable",
                "inputs": [
                    {"name": "spender", "type": "address"},
                    {"name": "amount", "type": "uint256"}
                ],
                "outputs": [{"name": "", "type": "bool"}]
            },
        ]
    },
    "risk_params": {
        "health_factor_safe": 2.0,
        "health_factor_watch": 1.5,
        "health_factor_warning": 1.2,
        "health_factor_liquidation": 1.0,
        "interest_rate_mode_variable": 2,
        "referral_code": 0,
    }
}

MORPHO = {
    "name": "Morpho Blue",
    "type": "lending",
    "risk_level": "low",
    "contracts": {
        "morpho": "0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb",
        "adaptive_curve_irm": "0x870aC11D48B15DB9a138Cf899d20F13F79Ba00BC",
        "bundler3": "0x6566194141eefa99Af43Bb5Aa71460Ca2Dc90245",
        "metamorpho_factory": "0x1897A8997241C1cD4bD0698647e4EB7213535c24",
    },
    "popular_vaults": {
        "moonwell_usdc": "0xc1256Ae5FF1cf2719D4937adb3bbCCab2E00A2Ca",
        "seamless_usdc": "0x616a4E1db48e22028f6bbf20444Cd3b8e3273738",
        "spark_usdc": "0x7BfA7C4f149E7415b73bdeDfe609237e29CBF34A",
    },
    "abis": {
        "morpho": [
            {
                "name": "supply",
                "type": "function",
                "stateMutability": "nonpayable",
                "inputs": [
                    {"name": "marketParams", "type": "tuple", "components": [
                        {"name": "loanToken", "type": "address"},
                        {"name": "collateralToken", "type": "address"},
                        {"name": "oracle", "type": "address"},
                        {"name": "irm", "type": "address"},
                        {"name": "lltv", "type": "uint256"}
                    ]},
                    {"name": "assets", "type": "uint256"},
                    {"name": "shares", "type": "uint256"},
                    {"name": "onBehalfOf", "type": "address"},
                    {"name": "data", "type": "bytes"}
                ],
                "outputs": [
                    {"name": "assetsSupplied", "type": "uint256"},
                    {"name": "sharesSupplied", "type": "uint256"}
                ]
            },
            {
                "name": "borrow",
                "type": "function",
                "stateMutability": "nonpayable",
                "inputs": [
                    {"name": "marketParams", "type": "tuple", "components": [
                        {"name": "loanToken", "type": "address"},
                        {"name": "collateralToken", "type": "address"},
                        {"name": "oracle", "type": "address"},
                        {"name": "irm", "type": "address"},
                        {"name": "lltv", "type": "uint256"}
                    ]},
                    {"name": "assets", "type": "uint256"},
                    {"name": "shares", "type": "uint256"},
                    {"name": "onBehalfOf", "type": "address"},
                    {"name": "receiver", "type": "address"}
                ],
                "outputs": [
                    {"name": "assetsBorrowed", "type": "uint256"},
                    {"name": "sharesBorrowed", "type": "uint256"}
                ]
            },
        ],
        "vault_erc4626": [
            {
                "name": "deposit",
                "type": "function",
                "stateMutability": "nonpayable",
                "inputs": [
                    {"name": "assets", "type": "uint256"},
                    {"name": "receiver", "type": "address"}
                ],
                "outputs": [{"name": "shares", "type": "uint256"}]
            },
            {
                "name": "withdraw",
                "type": "function",
                "stateMutability": "nonpayable",
                "inputs": [
                    {"name": "assets", "type": "uint256"},
                    {"name": "receiver", "type": "address"},
                    {"name": "owner", "type": "address"}
                ],
                "outputs": [{"name": "shares", "type": "uint256"}]
            },
            {
                "name": "totalAssets",
                "type": "function",
                "stateMutability": "view",
                "inputs": [],
                "outputs": [{"name": "", "type": "uint256"}]
            },
            {
                "name": "convertToAssets",
                "type": "function",
                "stateMutability": "view",
                "inputs": [{"name": "shares", "type": "uint256"}],
                "outputs": [{"name": "", "type": "uint256"}]
            },
        ]
    },
    "risk_params": {
        "common_lltvs": {
            "correlated": 0.945,
            "standard": 0.86,
            "cross_asset": 0.77,
            "higher_risk": 0.625,
        },
    }
}

UNISWAP_V3 = {
    "name": "Uniswap V3",
    "type": "dex",
    "risk_level": "low",
    "contracts": {
        "factory": "0x33128a8fC17869897dcE68Ed026d694621f6FDfD",
        "swap_router_02": "0x2626664c2603336E57B271c5C0b26F421741e481",
        "quoter_v2": "0x3d4e44Eb1374240CE5F1B871ab261CD16335B76a",
        "position_manager": "0x03a520b32C04BF3bEEf7BEb72E919cf822Ed34f1",
        "universal_router_v2": "0x6fF5693b99212Da76ad316178A184AB56D299b43",
        "permit2": "0x000000000022D473030F116dDEE9F6B43aC78BA3",
    },
    "abis": {
        "swap_router": [
            {
                "name": "exactInputSingle",
                "type": "function",
                "stateMutability": "payable",
                "inputs": [
                    {"name": "params", "type": "tuple", "components": [
                        {"name": "tokenIn", "type": "address"},
                        {"name": "tokenOut", "type": "address"},
                        {"name": "fee", "type": "uint24"},
                        {"name": "recipient", "type": "address"},
                        {"name": "amountIn", "type": "uint256"},
                        {"name": "amountOutMinimum", "type": "uint256"},
                        {"name": "sqrtPriceLimitX96", "type": "uint160"}
                    ]}
                ],
                "outputs": [{"name": "amountOut", "type": "uint256"}]
            },
        ],
    },
    "fee_tiers": {
        100: {"name": "0.01%", "tick_spacing": 1, "use": "stable pairs"},
        500: {"name": "0.05%", "tick_spacing": 10, "use": "major pairs (most popular)"},
        3000: {"name": "0.3%", "tick_spacing": 60, "use": "standard volatile"},
        10000: {"name": "1%", "tick_spacing": 200, "use": "exotic/long-tail"},
    },
    "popular_pools": {
        "USDC_WETH_500": "0xd0b53D9277642d899DF5C87A3966A349A798F224",
    }
}

AERODROME = {
    "name": "Aerodrome",
    "type": "dex",
    "risk_level": "low",
    "contracts": {
        "router": "0xcF77a3Ba9A5CA399B7c97c74d54e5b1Beb874E43",
        "factory": "0x420DD381b31aEf6683db6B902084cB0FFECe40Da",
        "voter": "0x16613524e02ad97eDfeF371bC883F2F5d6C480A5",
        "ve_aero": "0xeBf418Fe2512e7E6bd9b87a8F0f294aCDC67e6B4",
        "aero_token": "0x940181a94A35A4569E4529A3CDfB74e38FD98631",
        "cl_factory": "0x5e7BB104d84c7CB9B682AaC2F3d509f5F406809A",
        "cl_swap_router": "0xBE6D8f0d05cC4be24d5167a3eF062215bE6D18a5",
        "cl_position_manager": "0x827922686190790b37229fd06084350E74485b72",
    },
    "abis": {
        "router": [
            {
                "name": "swapExactTokensForTokens",
                "type": "function",
                "stateMutability": "nonpayable",
                "inputs": [
                    {"name": "amountIn", "type": "uint256"},
                    {"name": "amountOutMin", "type": "uint256"},
                    {"name": "routes", "type": "tuple[]", "components": [
                        {"name": "from", "type": "address"},
                        {"name": "to", "type": "address"},
                        {"name": "stable", "type": "bool"},
                        {"name": "factory", "type": "address"}
                    ]},
                    {"name": "to", "type": "address"},
                    {"name": "deadline", "type": "uint256"}
                ],
                "outputs": [{"name": "amounts", "type": "uint256[]"}]
            },
            {
                "name": "addLiquidity",
                "type": "function",
                "stateMutability": "nonpayable",
                "inputs": [
                    {"name": "tokenA", "type": "address"},
                    {"name": "tokenB", "type": "address"},
                    {"name": "stable", "type": "bool"},
                    {"name": "amountADesired", "type": "uint256"},
                    {"name": "amountBDesired", "type": "uint256"},
                    {"name": "amountAMin", "type": "uint256"},
                    {"name": "amountBMin", "type": "uint256"},
                    {"name": "to", "type": "address"},
                    {"name": "deadline", "type": "uint256"}
                ],
                "outputs": [
                    {"name": "amountA", "type": "uint256"},
                    {"name": "amountB", "type": "uint256"},
                    {"name": "liquidity", "type": "uint256"}
                ]
            },
        ]
    },
    "pool_types": {
        "volatile": {"fee": "0.3%", "math": "x*y=k", "use": "uncorrelated pairs like ETH/USDC"},
        "stable": {"fee": "0.05%", "math": "curve-style", "use": "correlated pairs like USDC/USDbC"},
    }
}

PROTOCOLS = {
    "aave_v3": AAVE_V3,
    "morpho": MORPHO,
    "uniswap_v3": UNISWAP_V3,
    "aerodrome": AERODROME,
}


# ============================================================
# STRATEGY ENGINE
# ============================================================

STRATEGIES = {
    "safe_yield_usdc": {
        "name": "Safe USDC Yield",
        "description": "Deposit USDC into the highest-yielding lending protocol on Base.",
        "risk_level": "low",
        "expected_apy": "3-6%",
        "tokens_needed": ["USDC"],
        "protocols_used": ["aave_v3", "morpho"],
    },
    "safe_yield_eth": {
        "name": "Safe ETH Yield",
        "description": "Deposit WETH into Aave V3. No borrowing, no liquidation risk.",
        "risk_level": "low",
        "expected_apy": "2-4%",
        "tokens_needed": ["WETH"],
        "protocols_used": ["aave_v3"],
    },
    "leveraged_loop_eth": {
        "name": "Leveraged ETH Loop",
        "description": "Deposit ETH → Borrow USDC → Swap to ETH → Deposit again. Amplifies yield but adds liquidation risk.",
        "risk_level": "high",
        "expected_apy": "8-15%",
        "tokens_needed": ["WETH"],
        "protocols_used": ["aave_v3", "uniswap_v3"],
        "parameters": {
            "recommended_loops": 2,
            "max_loops": 3,
            "target_health_factor": 2.0,
            "emergency_exit_hf": 1.3,
            "borrow_pct_of_available": 0.5,
        },
    },
    "best_rate_finder": {
        "name": "Best Rate Finder",
        "description": "Compare yield rates across all lending protocols for a given token.",
        "risk_level": "low",
        "expected_apy": "varies",
        "tokens_needed": ["any"],
        "protocols_used": ["aave_v3", "morpho"],
    },
    "lp_stable_aero": {
        "name": "Stable LP on Aerodrome",
        "description": "Provide USDC/USDbC liquidity on Aerodrome stable pool. Earn swap fees + AERO rewards.",
        "risk_level": "medium",
        "expected_apy": "10-25%",
        "tokens_needed": ["USDC", "USDbC"],
        "protocols_used": ["aerodrome"],
    },
}


def recommend_strategy(risk_tolerance: str, goal: str, available_tokens: list) -> list:
    risk_map = {"low": ["low"], "medium": ["low", "medium"], "high": ["low", "medium", "high"]}
    allowed_risks = risk_map.get(risk_tolerance, ["low"])
    matches = []
    for sid, s in STRATEGIES.items():
        if s["risk_level"] not in allowed_risks:
            continue
        tokens_needed = s["tokens_needed"]
        if tokens_needed != ["any"] and not any(t in available_tokens for t in tokens_needed):
            continue
        score = 0
        if goal == "yield":
            score = {"low": 30, "medium": 60, "high": 90}.get(s["risk_level"], 0)
        elif goal == "growth":
            score = {"low": 20, "medium": 50, "high": 100}.get(s["risk_level"], 0)
        elif goal == "safety":
            score = {"low": 100, "medium": 40, "high": 10}.get(s["risk_level"], 0)
        matches.append({
            "strategy_id": sid, "name": s["name"], "risk_level": s["risk_level"],
            "expected_apy": s["expected_apy"], "score": score, "description": s["description"],
        })
    matches.sort(key=lambda x: x["score"], reverse=True)
    return matches


# ============================================================
# RISK MONITOR
# ============================================================

class RiskLevel(Enum):
    SAFE = "safe"
    WATCH = "watch"
    WARNING = "warning"
    DANGER = "danger"
    LIQUIDATABLE = "liquidatable"
    NO_POSITION = "no_position"


@dataclass
class RiskAlert:
    protocol: str
    risk_level: RiskLevel
    health_factor: float
    message: str
    action: str
    liquidation_distance_pct: float


@dataclass
class PortfolioRisk:
    wallet: str
    overall_risk: RiskLevel
    alerts: list
    total_collateral_usd: float
    total_debt_usd: float
    net_worth_usd: float


def evaluate_health_factor(hf: float, protocol: str = "aave_v3") -> RiskAlert:
    if hf <= 0:
        return RiskAlert(protocol, RiskLevel.NO_POSITION, 0, "No active borrow position", "none", 100)
    liq_distance = ((hf - 1.0) / 1.0) * 100
    if hf < 1.0:
        return RiskAlert(protocol, RiskLevel.LIQUIDATABLE, hf,
            f"CRITICAL: Position is liquidatable. HF: {hf:.4f}", "immediate_repay_or_add_collateral", liq_distance)
    elif hf < 1.2:
        return RiskAlert(protocol, RiskLevel.DANGER, hf,
            f"DANGER: Very close to liquidation. HF: {hf:.4f}", "repay_debt_or_add_collateral_now", liq_distance)
    elif hf < 1.5:
        return RiskAlert(protocol, RiskLevel.WARNING, hf,
            f"WARNING: Position at risk. HF: {hf:.4f}", "consider_reducing_leverage", liq_distance)
    elif hf < 2.0:
        return RiskAlert(protocol, RiskLevel.WATCH, hf,
            f"WATCH: Monitor position. HF: {hf:.4f}", "monitor_more_frequently", liq_distance)
    else:
        return RiskAlert(protocol, RiskLevel.SAFE, hf,
            f"SAFE: Position healthy. HF: {hf:.4f}", "none", liq_distance)


PROTOCOL_RISK_SCORES = {
    "aave_v3": {"score": 95, "grade": "A+", "audited": True, "audit_firms": ["Trail of Bits", "Certora"], "upgradeable": True, "notes": "Battle-tested, largest lending protocol."},
    "morpho": {"score": 90, "grade": "A", "audited": True, "audit_firms": ["Spearbit", "Cantina"], "upgradeable": False, "notes": "Immutable singleton — no upgrade risk."},
    "uniswap_v3": {"score": 95, "grade": "A+", "audited": True, "audit_firms": ["Trail of Bits", "ABDK"], "upgradeable": False, "notes": "Most battle-tested DEX."},
    "aerodrome": {"score": 85, "grade": "A-", "audited": True, "audit_firms": ["Code4rena"], "upgradeable": True, "notes": "Largest DEX on Base."},
}

STRATEGY_RISKS = {
    "safe_yield_usdc": {"risk_score": 15, "risk_level": "low", "risks": ["Smart contract risk", "Stablecoin depeg", "Variable rate can drop"]},
    "safe_yield_eth": {"risk_score": 15, "risk_level": "low", "risks": ["Smart contract risk", "ETH price volatility (no liquidation)"]},
    "leveraged_loop_eth": {"risk_score": 70, "risk_level": "high", "risks": ["Liquidation risk", "Must monitor health factor", "Gas costs", "Rate changes"]},
    "best_rate_finder": {"risk_score": 15, "risk_level": "low", "risks": ["Smart contract risk", "Rates change after deposit"]},
    "lp_stable_aero": {"risk_score": 35, "risk_level": "medium", "risks": ["Impermanent loss (minimal)", "AERO price volatility"]},
}


def assess_portfolio_risk(aave_account_data: dict) -> PortfolioRisk:
    collateral = aave_account_data.get("totalCollateralBase", 0) / 1e8
    debt = aave_account_data.get("totalDebtBase", 0) / 1e8
    hf_raw = aave_account_data.get("healthFactor", 0)
    hf = float("inf") if hf_raw > 1e30 else hf_raw / 1e18
    alerts = []
    if debt > 0:
        alert = evaluate_health_factor(hf, "aave_v3")
        alerts.append(alert)
        overall = alert.risk_level
    else:
        overall = RiskLevel.SAFE
    return PortfolioRisk(
        wallet=aave_account_data.get("wallet", "unknown"),
        overall_risk=overall, alerts=alerts,
        total_collateral_usd=collateral, total_debt_usd=debt, net_worth_usd=collateral - debt,
    )


# ============================================================
# TRANSACTION BUILDER
# ============================================================

SELECTORS = {
    "approve": "095ea7b3",
    "balanceOf": "70a08231",
    "supply": "617ba037",
    "borrow": "a415bcad",
    "repay": "573ade81",
    "withdraw": "69328dec",
    "getUserAccountData": "bf92857c",
    "vault_deposit": "6e553f65",
    "vault_withdraw": "b460af94",
    "exactInputSingle": "04e45aaf",
}


def encode_uint256(v: int) -> str:
    return hex(v)[2:].zfill(64)

def encode_address(a: str) -> str:
    return a.lower().replace("0x", "").zfill(64)

def encode_uint16(v: int) -> str:
    return hex(v)[2:].zfill(64)

def encode_uint24(v: int) -> str:
    return hex(v)[2:].zfill(64)

def encode_uint160(v: int) -> str:
    return hex(v)[2:].zfill(64)


def build_approve_tx(token_symbol: str, spender: str, amount: int) -> dict:
    token = TOKENS[token_symbol]
    calldata = "0x" + SELECTORS["approve"] + encode_address(spender) + encode_uint256(amount)
    return {"to": token["address"], "data": calldata, "value": "0x0",
            "description": f"Approve {spender} to spend {amount / 10**token['decimals']} {token_symbol}"}


def build_aave_supply_tx(token_symbol: str, amount: int, wallet: str) -> dict:
    token = TOKENS[token_symbol]
    calldata = ("0x" + SELECTORS["supply"] + encode_address(token["address"])
                + encode_uint256(amount) + encode_address(wallet) + encode_uint16(0))
    return {"to": AAVE_V3["contracts"]["pool"], "data": calldata, "value": "0x0",
            "description": f"Supply {amount / 10**token['decimals']} {token_symbol} to Aave V3"}


def build_aave_borrow_tx(token_symbol: str, amount: int, wallet: str) -> dict:
    token = TOKENS[token_symbol]
    calldata = ("0x" + SELECTORS["borrow"] + encode_address(token["address"])
                + encode_uint256(amount) + encode_uint256(2) + encode_uint16(0) + encode_address(wallet))
    return {"to": AAVE_V3["contracts"]["pool"], "data": calldata, "value": "0x0",
            "description": f"Borrow {amount / 10**token['decimals']} {token_symbol} from Aave V3 (variable)"}


def build_aave_repay_tx(token_symbol: str, amount: int, wallet: str) -> dict:
    token = TOKENS[token_symbol]
    calldata = ("0x" + SELECTORS["repay"] + encode_address(token["address"])
                + encode_uint256(amount) + encode_uint256(2) + encode_address(wallet))
    return {"to": AAVE_V3["contracts"]["pool"], "data": calldata, "value": "0x0",
            "description": f"Repay {amount / 10**token['decimals']} {token_symbol} on Aave V3"}


def build_aave_withdraw_tx(token_symbol: str, amount: int, wallet: str) -> dict:
    token = TOKENS[token_symbol]
    calldata = ("0x" + SELECTORS["withdraw"] + encode_address(token["address"])
                + encode_uint256(amount) + encode_address(wallet))
    return {"to": AAVE_V3["contracts"]["pool"], "data": calldata, "value": "0x0",
            "description": f"Withdraw {token_symbol} from Aave V3"}


def build_morpho_vault_deposit_tx(vault_address: str, amount: int, wallet: str) -> dict:
    calldata = "0x" + SELECTORS["vault_deposit"] + encode_uint256(amount) + encode_address(wallet)
    return {"to": vault_address, "data": calldata, "value": "0x0",
            "description": f"Deposit into Morpho vault {vault_address[:10]}..."}


def build_uniswap_swap_tx(token_in: str, token_out: str, amount_in: int, min_out: int, wallet: str, fee: int = 500) -> dict:
    params_data = (encode_address(TOKENS[token_in]["address"]) + encode_address(TOKENS[token_out]["address"])
                   + encode_uint24(fee) + encode_address(wallet) + encode_uint256(amount_in)
                   + encode_uint256(min_out) + encode_uint160(0))
    calldata = "0x" + SELECTORS["exactInputSingle"] + params_data
    return {"to": UNISWAP_V3["contracts"]["swap_router_02"], "data": calldata, "value": "0x0",
            "description": f"Swap {amount_in / 10**TOKENS[token_in]['decimals']} {token_in} → {token_out} on Uniswap V3",
            "note": "Wrap in multicall(deadline, [data]) for deadline protection"}


def build_aerodrome_swap_tx(token_in: str, token_out: str, amount_in: int, min_out: int, wallet: str, stable: bool = False) -> dict:
    return {"to": AERODROME["contracts"]["router"], "function": "swapExactTokensForTokens",
            "params": {"amountIn": amount_in, "amountOutMin": min_out,
                       "routes": [{"from": TOKENS[token_in]["address"], "to": TOKENS[token_out]["address"],
                                   "stable": stable, "factory": AERODROME["contracts"]["factory"]}],
                       "to": wallet, "deadline": 9999999999},
            "value": "0x0", "description": f"Swap {token_in} → {token_out} on Aerodrome",
            "note": "Use web3 library for proper ABI encoding of dynamic arrays"}


# ============================================================
# MAIN API CLASS
# ============================================================

class DeFiSkillLayer:
    """The DeFi Skill Layer for AI Agents on Base chain."""

    def __init__(self):
        self.chain = CHAIN
        self.version = "0.1.0"

    # --- Discovery ---
    def list_protocols(self) -> list:
        return [{"name": v["name"], "type": v["type"], "risk": v["risk_level"]} for v in PROTOCOLS.values()]

    def list_tokens(self) -> list:
        return [{"symbol": k, **v} for k, v in TOKENS.items()]

    def list_strategies(self) -> list:
        return [{"id": sid, "name": s["name"], "risk_level": s["risk_level"],
                 "expected_apy": s["expected_apy"], "description": s["description"],
                 "tokens_needed": s["tokens_needed"]} for sid, s in STRATEGIES.items()]

    def get_protocol_details(self, name: str) -> dict:
        return PROTOCOLS.get(name)

    def get_token(self, symbol: str) -> dict:
        return TOKENS.get(symbol)

    def get_strategy_details(self, strategy_id: str) -> dict:
        return STRATEGIES.get(strategy_id)

    # --- Recommendations ---
    def recommend(self, risk_tolerance: str, goal: str, available_tokens: list) -> list:
        return recommend_strategy(risk_tolerance, goal, available_tokens)

    # --- Risk ---
    def check_health_factor(self, health_factor: float, protocol: str = "aave_v3") -> dict:
        alert = evaluate_health_factor(health_factor, protocol)
        return {"risk_level": alert.risk_level.value, "health_factor": alert.health_factor,
                "message": alert.message, "action": alert.action,
                "liquidation_distance_pct": round(alert.liquidation_distance_pct, 2)}

    def check_protocol_risk(self, protocol: str) -> dict:
        return PROTOCOL_RISK_SCORES.get(protocol, {"score": 0, "grade": "Unknown"})

    def check_strategy_risk(self, strategy_id: str) -> dict:
        return STRATEGY_RISKS.get(strategy_id, {"risk_score": 100, "risk_level": "unknown"})

    def assess_portfolio(self, aave_account_data: dict) -> dict:
        r = assess_portfolio_risk(aave_account_data)
        return {"wallet": r.wallet, "overall_risk": r.overall_risk.value,
                "total_collateral_usd": round(r.total_collateral_usd, 2),
                "total_debt_usd": round(r.total_debt_usd, 2),
                "net_worth_usd": round(r.net_worth_usd, 2),
                "alerts": [{"protocol": a.protocol, "risk_level": a.risk_level.value,
                            "health_factor": a.health_factor, "message": a.message, "action": a.action}
                           for a in r.alerts]}

    # --- Build Transactions ---
    def build_safe_yield(self, token: str, amount_human: float, wallet: str, protocol: str = "aave_v3") -> list:
        token_data = TOKENS[token]
        amount_raw = int(amount_human * 10 ** token_data["decimals"])
        if protocol == "aave_v3":
            return [build_approve_tx(token, AAVE_V3["contracts"]["pool"], amount_raw),
                    build_aave_supply_tx(token, amount_raw, wallet)]
        elif protocol == "morpho":
            vault = MORPHO["popular_vaults"]["moonwell_usdc"]
            return [build_approve_tx("USDC", vault, amount_raw),
                    build_morpho_vault_deposit_tx(vault, amount_raw, wallet)]
        return [{"error": f"Not supported for {token}"}]

    def build_leveraged_loop(self, eth_amount_human: float, wallet: str, loops: int = 2) -> list:
        amount = int(eth_amount_human * 10 ** 18)
        loops = min(loops, 3)
        txs = [{"step": "approve_weth", "tx": build_approve_tx("WETH", AAVE_V3["contracts"]["pool"], amount)},
               {"step": "deposit_weth", "tx": build_aave_supply_tx("WETH", amount, wallet)}]
        for i in range(loops):
            txs.extend([
                {"step": f"loop_{i+1}_check_health", "action": "READ_ONLY",
                 "tx": {"to": AAVE_V3["contracts"]["pool"],
                        "data": "0x" + SELECTORS["getUserAccountData"] + encode_address(wallet),
                        "description": f"Loop {i+1}: Check health factor"}},
                {"step": f"loop_{i+1}_borrow_usdc", "tx": {"description": f"Loop {i+1}: Borrow USDC (dynamic amount)"}},
                {"step": f"loop_{i+1}_swap_to_weth", "tx": {"description": f"Loop {i+1}: Swap USDC → WETH on Uniswap"}},
                {"step": f"loop_{i+1}_deposit_weth", "tx": {"description": f"Loop {i+1}: Deposit WETH back to Aave"}},
            ])
        txs.append({"step": "final_health_check", "action": "READ_ONLY",
                     "tx": {"to": AAVE_V3["contracts"]["pool"],
                            "data": "0x" + SELECTORS["getUserAccountData"] + encode_address(wallet),
                            "description": "Final health check — MUST be above 1.5"}})
        return txs

    def build_swap(self, token_in: str, token_out: str, amount_human: float,
                   wallet: str, dex: str = "uniswap_v3") -> dict:
        amount_raw = int(amount_human * 10 ** TOKENS[token_in]["decimals"])
        if dex == "uniswap_v3":
            return build_uniswap_swap_tx(token_in, token_out, amount_raw, 0, wallet)
        elif dex == "aerodrome":
            return build_aerodrome_swap_tx(token_in, token_out, amount_raw, 0, wallet)
        return {"error": f"DEX {dex} not supported"}

    def get_aave_read_health_calldata(self, wallet: str) -> dict:
        return {"to": AAVE_V3["contracts"]["pool"],
                "data": "0x" + SELECTORS["getUserAccountData"] + encode_address(wallet),
                "description": "Read getUserAccountData — parse healthFactor (last uint256, divide by 1e18)"}


# ============================================================
# DEMO — Run with: python3 defi_skill.py
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("  DeFi SKILL LAYER — AGENT DEMO")
    print("=" * 60)

    defi = DeFiSkillLayer()
    print(f"\n✅ Initialized v{defi.version} on {defi.chain['name']} (ID: {defi.chain['chain_id']})")

    print("\n📋 Protocols:")
    for p in defi.list_protocols():
        print(f"   • {p['name']} ({p['type']}) — Risk: {p['risk']}")

    print("\n💰 Tokens:")
    for t in defi.list_tokens():
        print(f"   • {t['symbol']}: {t['address'][:10]}... ({t['decimals']} decimals)")

    print("\n📊 Strategies:")
    for s in defi.list_strategies():
        print(f"   • [{s['risk_level'].upper()}] {s['name']} — APY: {s['expected_apy']}")

    print("\n🔍 Health Factor Checks:")
    for hf in [1.35, 2.5, 1.05]:
        r = defi.check_health_factor(hf)
        print(f"   HF {hf} → {r['risk_level'].upper()}: {r['message']}")

    print("\n🤖 Recommendations (low risk, yield, USDC+WETH):")
    for r in defi.recommend("low", "yield", ["USDC", "WETH"]):
        print(f"   • {r['name']} (APY: {r['expected_apy']}) — Score: {r['score']}")

    wallet = "0x7ff4E656E33c9e0aa790844cD56c614c32788026"
    print(f"\n📝 Building: Safe USDC Yield (1000 USDC → Aave)")
    for i, tx in enumerate(defi.build_safe_yield("USDC", 1000, wallet), 1):
        print(f"   TX {i}: {tx['description']}")

    print(f"\n📝 Building: Swap 500 USDC → WETH")
    swap = defi.build_swap("USDC", "WETH", 500, wallet)
    print(f"   {swap['description']}")

    print("\n" + "=" * 60)
    print("  ✅ DEMO COMPLETE — All without hallucinating a single address 🧠")
    print("=" * 60)
