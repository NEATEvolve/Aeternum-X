# On-Chain Audit — Unofficial `ARCANA` Solana Token

Snapshot verified: **2026-12-06** (Solana mainnet slot `478250758`)  
Status: `VERIFIED`

## Bottom Line

A Solana token named **`Arcana.Aeternum` (`ARCANA`)** exists on-chain, but **live RPC and DEX aggregator forensics strongly indicate it is a dormant, unrelated third-party ticker-squat** created on DEXScreener's Moonshot launchpad rather than an official creator-backed launch.

Do **not** treat this token as an official puzzle artifact or financial instrument.

## Verified Token Metadata

| Field | Value | Source |
| --- | --- | --- |
| **Mint Address** | `EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon` | Solana RPC / Jupiter Lite API |
| **Name / Symbol** | `Arcana.Aeternum` / `ARCANA` | Jupiter Lite API |
| **Token Program** | `TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA` (`spl-token`) | Solana RPC (`getAccountInfo`) |
| **Supply / Decimals** | `1,000,000,000` (`1000000000000000` raw) / `6` decimals | Solana RPC (`getTokenSupply`) |
| **Mint Authority** | `null` (disabled) | Solana RPC (`getAccountInfo`) |
| **Freeze Authority** | `null` (disabled) | Solana RPC (`getAccountInfo`) |
| **Launchpad** | `moonshot` (`met-dbc`, partner `FbKf76ucsQssF7XZBuzScdJfugtsSKwZFYztKsMEhWZM`) | Jupiter Lite API |
| **Created At (UTC)** | `2026-11-29T00:46:24Z` | Solana RPC & Jupiter Lite API |
| **Deployer (`dev`)** | `14ZmvqkfaLktiWh2S7efeNpzQqQZ5RxxEae3ufepjiyp` | Jupiter Lite API |
| **Factory History** | `176,975` tokens minted; `92` migrated (**`0.052%`**) | Jupiter Lite API (`audit`) |
| **Holder Count** | `6` wallets (`topHoldersPercentage`: `0.5349%`) | Jupiter Lite API |
| **Price / FDV / MCap** | `$0.000005056` / `$5,056.24` *(unbonded curve baseline)* | Jupiter Lite API (`priceBlockId: 475641023`) |
| **Liquidity** | `$31.49` | Jupiter Lite API |
| **Organic Score** | `0` (`low`) | Jupiter Lite API |
| **DexScreener Pairs** | `null` (no graduated DEX pair) | `api.dexscreener.com/latest/dex/tokens/...` |
| **Last Jupiter Update** | `2026-12-01T05:54:12Z` (`stats24h.volumeChange: -100`) | Jupiter Lite API |

## Complete Mint Transaction History (`6` Lifetime Transactions)

Queried via `getSignaturesForAddress` against `EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon`:

| # | Timestamp (UTC) | Signature | Status |
| --- | --- | --- | --- |
| 1 | `2026-11-29 00:46:24Z` | `2Hhc9DmcjfATL91KKpY2RzZeRV8fFRBAaqY3mKpcZMufoJNHgsb7Sxb4NF4WbAegbBhrWTP67kBi4RSWuGUEtLgU` | OK *(mint creation)* |
| 2 | `2026-11-29 00:48:05Z` | `4KWXiAXoDTRigkndFP3yctPNWhb13Bu396Z6cVTgDwKV58JaU4MYBScWaYXFGphskRMRkUwXsMxXkqWKuvkpekrC` | OK |
| 3 | `2026-11-29 04:41:24Z` | `5xH6sdyzqEXLwPA3rdLLMqsfTmqPG8dEb8jqVC6N8QYL3V4FkCiYntojAd1togRXWhJGwWJHJV3YWqJscetxqi8Y` | OK |
| 4 | `2026-11-29 16:40:39Z` | `PQhFZryfn6zsevECk4CEug2hqrtmKZnLC66w5qT6phXymsMrU1ZAxLVWnWF4NjLhfVr5kQAsBmyBMsw5esskhEQ` | OK |
| 5 | `2026-11-30 04:00:38Z` | `5dUxLaZJMmLpVBKNZYKFLfh5fypHYvVUvEBow8YX427aAqZSEBsBrdRhZgHJsUssJXXtLSERyzyuuhPS45nqkVfZ` | OK |
| 6 | `2026-11-30 05:16:42Z` | `2BQ22VES4yNVn2o519d7eZr4CznG3k5zfqvHkGsx8T4zKc3w93dL48sgzCX1ThLGE4sNeb5JdQh9WF2z6ubbewyM` | OK *(latest)* |

No transactions touched the mint address between `2026-11-30T05:16:42Z` and `2026-12-06`.

## Companion Handle Token Check

Queried `https://lite-api.jup.ag/tokens/v2/search` on `2026-12-06` for related campaign identifiers:

| Query | Matches |
| --- | --- |
| `arcana.aeternum` | `1` (`EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon`) |
| `initium.aeternum` | `0` |
| `codex.aeternum` | `0` |
| `aeternumsecret` | `0` |

## Why This Looks Unofficial

1. **Shared launchpad factory:** The `...moon` suffix and deployer address `14ZmvqkfaLktiWh2S7efeNpzQqQZ5RxxEae3ufepjiyp` represent the shared Moonshot / Meteora DBC factory (`176,975` unrelated tokens launched, only `92` migrated). Anyone can create a token there for a nominal fee.
2. **Dead immediately after creation:** Minted right as `@arcana.aeternum` gained traction on Nov 29, received only 5 follow-up transactions over ~28.5 hours, and went completely dormant six days before the Dec 4 Telegram launch.
3. **Near-zero real capital:** `$31.49` liquidity across `6` holders (`~0.53%` held outside the bonding curve); the `$5,056` FDV simply reflects the unbonded Moonshot starting curve valuation.
4. **Zero official promotion:** Neither the three TikTok handles nor the Dec 4 `t.me/aeternumsecret` notices reference this contract address.

## Reproduction

Run the read-only snapshot script from the repository root:

```powershell
python tools\solana_token_check.py
```
