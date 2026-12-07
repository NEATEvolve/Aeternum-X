# On-Chain Audit — Unofficial `ARCANA` Solana Token

Snapshot verified: **2026-12-06** (Solana mainnet slot `478250758`); delta updated **2026-12-07 (`10:09–10:10 UTC`)** (tx #7 at slot `478448806`; [2026-12-07 OSINT](../Evidence/2026-12-07_core-aeternum-osint/README.md))  
Status: `VERIFIED`

## Bottom Line

A Solana token named **`Arcana.Aeternum` (`ARCANA`)** exists on-chain, but **live RPC and DEX aggregator forensics strongly indicate it is a tiny, unrelated third-party ticker-squat** created on DEXScreener's Moonshot launchpad rather than an official creator-backed launch. After nearly 7 days of complete dormancy (`6 d 23 h 02 m 01 s`), a single existing holder executed a full exit of `881,072.301416 ARCANA` (`$4.43` gross curve outflow) on `2026-12-07T04:18:43Z`, reducing holders from `6` to `5`.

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
| **Holder Count** | **`5` wallets** *(down from `6` on Dec 6; prior `topHoldersPercentage`: `0.5349%`)* | Jupiter Lite API (`2026-12-07T10:10Z`) |
| **Price / FDV / MCap** | `$0.000005057` / `$5,056.83` *(unbonded curve; Dec 6: `$5,056.24`; DexScreener FDV `$5,058.42`)* | Jupiter Lite API / DexScreener |
| **Liquidity** | **`$27.04`** *(down `-$4.45` / `-14.1%` from `$31.49` on Dec 6)* | Jupiter Lite API (`2026-12-07T10:10Z`) |
| **Organic Score** | `0` (`low`) | Jupiter Lite API |
| **DexScreener Pairs** | **`1` unbonded curve pair** (`meteoradbc`, `EMtgGErzCbYxBPedzmGG6KWEa4dG2SetzsrPxEtsveZi`, newly indexed after tx #7; `volume.h24 = $4.45`, `0` buys / `1` sell; Dec 6: `null`) | `api.dexscreener.com` (`2026-12-07T10:10Z`) |
| **24h Activity (Jupiter)** | `numSells: 1`, `numTraders: 1`, `sellVolume: $4.46` *(prior Dec 6 baseline: last update `2026-12-01T05:54:12Z`, volume `-100`)* | Jupiter Lite API (`2026-12-07T10:10Z`) |

## Complete Mint Transaction History (`7` Lifetime Transactions)

Queried via `getSignaturesForAddress` against `EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon`:

| # | Timestamp (UTC) | Signature | Status |
| --- | --- | --- | --- |
| 1 | `2026-11-29 00:46:24Z` | `2Hhc9DmcjfATL91KKpY2RzZeRV8fFRBAaqY3mKpcZMufoJNHgsb7Sxb4NF4WbAegbBhrWTP67kBi4RSWuGUEtLgU` | OK *(mint creation)* |
| 2 | `2026-11-29 00:48:05Z` | `4KWXiAXoDTRigkndFP3yctPNWhb13Bu396Z6cVTgDwKV58JaU4MYBScWaYXFGphskRMRkUwXsMxXkqWKuvkpekrC` | OK |
| 3 | `2026-11-29 04:41:24Z` | `5xH6sdyzqEXLwPA3rdLLMqsfTmqPG8dEb8jqVC6N8QYL3V4FkCiYntojAd1togRXWhJGwWJHJV3YWqJscetxqi8Y` | OK |
| 4 | `2026-11-29 16:40:39Z` | `PQhFZryfn6zsevECk4CEug2hqrtmKZnLC66w5qT6phXymsMrU1ZAxLVWnWF4NjLhfVr5kQAsBmyBMsw5esskhEQ` | OK |
| 5 | `2026-11-30 04:00:38Z` | `5dUxLaZJMmLpVBKNZYKFLfh5fypHYvVUvEBow8YX427aAqZSEBsBrdRhZgHJsUssJXXtLSERyzyuuhPS45nqkVfZ` | OK |
| 6 | `2026-11-30 05:16:42Z` | `2BQ22VES4yNVn2o519d7eZr4CznG3k5zfqvHkGsx8T4zKc3w93dL48sgzCX1ThLGE4sNeb5JdQh9WF2z6ubbewyM` | OK |
| 7 | **`2026-12-07 04:18:43Z`** | `3faLF2yTNVUwY3wrmzpwkt8mTC25jHPEqjLFMBaHBYXAmNdRBSx7AwTSr1gVFhTzVAT8CideETKddJmk2dSf7Kcc` | OK *(slot `478448806`, full holder exit — latest)* |

### Transaction #7 Breakdown (`2026-12-07T04:18:43Z`, `VERIFIED`)

After **`6 d 23 h 02 m 01 s`** of dormancy (since tx #6 on `2026-11-30T05:16:42Z`), a single retail holder exited their entire position *(retail signer wallet intentionally omitted per privacy/minimization rules; see [targeted_infra_core_2026-12-07.json](../Evidence/2026-12-07_core-aeternum-osint/targeted_infra_core_2026-12-07.json))*:
- **Tokens sold:** **`881,072.301416 ARCANA`** (`0.0881%` of the 1B supply) returned to the Meteora DBC bonding curve (`EMtgGErzCbYxBPedzmGG6KWEa4dG2SetzsrPxEtsveZi`; vault `993,738,637.881267 -> 994,619,710.182683 ARCANA`), closing the seller's token account (`fee: 62,232` lamports).
- **USDC flow (`EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`):** Curve USDC vault moved `31.661184 -> 27.226631 USDC` (**`-4.434553 USDC` gross curve delta**): **`3.444554 USDC` net** to the exiting holder + **`0.989999 USDC`** to the protocol fee account.
- **Aggregator impact:** Holders **`6 -> 5` (`-1`)**, Jupiter liquidity **`$31.49 -> $27.04` (`-$4.45` / `-14.1%`)**, and DexScreener indexed the unbonded `meteoradbc` pair (`fdv = $5,058.42`, `volume.h24 = $4.45`, `0` buys / `1` sell). This represents a tiny retail exit, not an official launch or accumulation.

## Companion Handle Token Check

Queried `https://lite-api.jup.ag/tokens/v2/search` on `2026-12-06` and re-checked with `@core.aeternum` / `aeternumcouncil` terms on `2026-12-07T10:10Z` (`0` DexScreener campaign pairs as well):

| Query | Matches |
| --- | --- |
| `arcana.aeternum` | `1` (`EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon`) |
| `initium.aeternum` | `0` |
| `codex.aeternum` | `0` |
| `core.aeternum` / `coreaeternum` / `core aeternum` / `aeternum core` | `0` *(checked `2026-12-07`)* |
| `aeternumcouncil` | `0` *(checked `2026-12-07`)* |
| `aeternumsecret` | `0` |

## Why This Looks Unofficial

1. **Shared launchpad factory:** The `...moon` suffix and deployer address `14ZmvqkfaLktiWh2S7efeNpzQqQZ5RxxEae3ufepjiyp` represent the shared Moonshot / Meteora DBC factory (`176,975` unrelated tokens launched, only `92` migrated). Anyone can create a token there for a nominal fee.
2. **Inactive immediately after creation:** Minted right as `@arcana.aeternum` gained traction on Nov 29, received only `5` follow-up transactions over ~`28.5` hours, went completely dormant for nearly `7` days, and saw only a single **`$4.43` gross exit** on Dec 7 (`7` lifetime txs total).
3. **Near-zero real capital:** `$27.04` liquidity across `5` remaining holders (`~0.54%` held outside the bonding curve vault `994,619,710 / 1,000,000,000`); the `~$5,057` FDV simply reflects the unbonded Moonshot starting curve valuation.
4. **Zero official promotion:** None of the TikTok accounts (`@arcana`, `@initium`, `@codex`, `@core`) nor `t.me/aeternumsecret` Posts 1–3 reference this contract address.

## Reproduction

Run the read-only snapshot script from the repository root:

```powershell
python tools\solana_token_check.py
```
