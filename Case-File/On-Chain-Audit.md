# On-Chain Audit — Unofficial `ARCANA` Solana Token

Snapshot verified: **2026-12-06** (Solana mainnet slot `478250758`); deltas updated **2026-12-07 (`10:09–10:10 UTC`)** (tx #7 at slot `478448806`) and **2026-12-10 (`14:04 UTC`)** (slot `479826500`; tx #8 at slot `479738860`; [2026-12-10 OSINT](../Evidence/OSINT-And-Radar/2026-12-10/README.md))  
Status: `VERIFIED`

## Bottom Line

A Solana token named **`Arcana.Aeternum` (`ARCANA`)** exists on-chain, but **live RPC and DEX aggregator forensics strongly indicate it is a tiny, unrelated third-party ticker-squat** created on DEXScreener's Moonshot launchpad rather than an official creator-backed launch. Following nearly 7 days of dormancy, two existing retail holders fully exited — `881,072.301416 ARCANA` (`$4.43` gross curve outflow) on `2026-12-07T04:18:43Z` (tx #7) and **`2,775,411.440918 ARCANA` (`$13.92` gross curve outflow)** on **`2026-12-10T08:51:28Z`** (tx #8) — slashing the real on-chain curve USDC reserve **`-51.1%`** from `27.23` to **`13.31 USDC`** and reducing holders from `6` to **`4`**.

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
| **Factory History** | `176,975` tokens minted; `92` migrated (**`0.052%`**) *(baseline Dec 6 audit)* | Jupiter Lite API (`audit`) |
| **Holder Count** | **`4` wallets** *(down from `5` on Dec 7 and `6` on Dec 6; Jupiter cached `topHoldersPercentage`: `0.538%` stale vs. `0.2605%` actual outside-curve balance)* | Jupiter Lite API & Solana RPC (`2026-12-10T14:04Z`) |
| **Price / FDV / MCap** | `$0.000005039` / `$5,038.95` *(unbonded curve; DexScreener FDV `$5,039.97`; `priceBlockId=479738860`)* | Jupiter Lite API / DexScreener |
| **Curve USDC Reserve (RPC)** | **`13.308571 USDC`** *(down **`-13.918060 USDC` / `-51.1%`** from `27.226631 USDC` on Dec 7; **Jupiter cached `liquidity` remained stale at `$27.04`**)* | Authoritative Solana RPC (`2026-12-10T14:04Z`) |
| **Organic Score** | `0` (`low`) | Jupiter Lite API |
| **DexScreener Pairs** | **`1` unbonded curve pair** (`meteoradbc`, `EMtgGErzCbYxBPedzmGG6KWEa4dG2SetzsrPxEtsveZi`; `volume.h24 = $13.98`, `0` buys / `1` sell) | `api.dexscreener.com` (`2026-12-10T14:04Z`) |
| **24h Activity (Jupiter)** | `sellVolume: $13.99` (`updated_at: 2026-12-10T12:45:31Z`) | Jupiter Lite API (`2026-12-10T14:04Z`) |

## Complete Mint Transaction History (`8` Lifetime Transactions)

Queried via `getSignaturesForAddress` against `EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon`:

| # | Timestamp (UTC) | Signature | Status |
| --- | --- | --- | --- |
| 1 | `2026-11-29 00:46:24Z` | `2Hhc9DmcjfATL91KKpY2RzZeRV8fFRBAaqY3mKpcZMufoJNHgsb7Sxb4NF4WbAegbBhrWTP67kBi4RSWuGUEtLgU` | OK *(mint creation)* |
| 2 | `2026-11-29 00:48:05Z` | `4KWXiAXoDTRigkndFP3yctPNWhb13Bu396Z6cVTgDwKV58JaU4MYBScWaYXFGphskRMRkUwXsMxXkqWKuvkpekrC` | OK |
| 3 | `2026-11-29 04:41:24Z` | `5xH6sdyzqEXLwPA3rdLLMqsfTmqPG8dEb8jqVC6N8QYL3V4FkCiYntojAd1togRXWhJGwWJHJV3YWqJscetxqi8Y` | OK |
| 4 | `2026-11-29 16:40:39Z` | `PQhFZryfn6zsevECk4CEug2hqrtmKZnLC66w5qT6phXymsMrU1ZAxLVWnWF4NjLhfVr5kQAsBmyBMsw5esskhEQ` | OK |
| 5 | `2026-11-30 04:00:38Z` | `5dUxLaZJMmLpVBKNZYKFLfh5fypHYvVUvEBow8YX427aAqZSEBsBrdRhZgHJsUssJXXtLSERyzyuuhPS45nqkVfZ` | OK |
| 6 | `2026-11-30 05:16:42Z` | `2BQ22VES4yNVn2o519d7eZr4CznG3k5zfqvHkGsx8T4zKc3w93dL48sgzCX1ThLGE4sNeb5JdQh9WF2z6ubbewyM` | OK |
| 7 | `2026-12-07 04:18:43Z` | `3faLF2yTNVUwY3wrmzpwkt8mTC25jHPEqjLFMBaHBYXAmNdRBSx7AwTSr1gVFhTzVAT8CideETKddJmk2dSf7Kcc` | OK *(slot `478448806`, full retail exit)* |
| 8 | **`2026-12-10 08:51:28Z`** | `HZqmorLWsKJnJtaBAhuJ32mFcyngCwZhN83ZM6aRYrhjSHHANTohrKPKTRCZJB9moHn7wXXQUbNhgVPWbMxib9J` | OK *(slot `479738860`, second full retail exit — latest)* |

### Transaction #7 Breakdown (`2026-12-07T04:18:43Z`, `VERIFIED`)

After **`6 d 23 h 02 m 01 s`** of dormancy (since tx #6 on `2026-11-30T05:16:42Z`), a single retail holder exited their entire position *(retail signer wallet intentionally omitted per privacy/minimization rules; see [targeted_infra_core_2026-12-07.json](../Evidence/OSINT-And-Radar/2026-12-07/targeted_infra_core_2026-12-07.json))*:
- **Tokens sold:** **`881,072.301416 ARCANA`** (`0.0881%` of the 1B supply) returned to the Meteora DBC bonding curve (`EMtgGErzCbYxBPedzmGG6KWEa4dG2SetzsrPxEtsveZi`; vault `993,738,637.881267 -> 994,619,710.182683 ARCANA`), closing the seller's token account (`fee: 62,232` lamports).
- **USDC flow (`EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`):** Curve USDC vault moved `31.661184 -> 27.226631 USDC` (**`-4.434553 USDC` gross curve delta**): **`3.444554 USDC` net** to the exiting holder + **`0.989999 USDC`** to the protocol fee account.
- **Aggregator impact:** Holders **`6 -> 5` (`-1`)**, Jupiter liquidity **`$31.49 -> $27.04` (`-$4.45` / `-14.1%`)**, and DexScreener indexed the unbonded `meteoradbc` pair (`fdv = $5,058.42`, `volume.h24 = $4.45`, `0` buys / `1` sell).

### Transaction #8 Breakdown (`2026-12-10T08:51:28Z`, `VERIFIED`)

Three days later, in slot **`479738860`**, a **second retail holder executed a full exit** via Jupiter v6 (`JUP6...`) -> Meteora DBC (`dbcij3...`, pool `EMtgGErzCbYxBPedzmGG6KWEa4dG2SetzsrPxEtsveZi`; retail signer wallet intentionally omitted per privacy rules; see [targeted_infra_and_copycat_2026-12-10.json](../Evidence/OSINT-And-Radar/2026-12-10/targeted_infra_and_copycat_2026-12-10.json)):
- **Tokens sold:** **`2,775,411.440918 ARCANA`** (`0.2775%` of the 1B supply) returned to the bonding curve (`994,619,710.182683 -> 997,395,121.623601 ARCANA`, leaving only **`2,604,878.38 ARCANA` [`0.2605%`]** held outside the curve vault), closing the seller's token account (`fee: 62,215` lamports).
- **USDC flow (`EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`):** Curve USDC vault plunged `27.226631 -> 13.308571 USDC` (**`-13.918060 USDC` gross curve outflow, `-51.1%`**): **`12.928061 USDC` net** to the exiting holder + **`0.989999 USDC`** protocol fee.
- **Aggregator impact & staleness caveat:** Jupiter Lite API updated `holderCount` **`5 -> 4` (`-1`)**, `usdPrice = $0.000005039`, `mcap = $5,038.95`, and `sellVolume = $13.99` (DexScreener `volume.h24 = $13.98`, `fdv = $5,039.97`, `1` sell), **yet Jupiter's cached `liquidity` field remained stale at `$27.04`** (and `topHoldersPercentage = 0.538%`) despite authoritative Solana RPC confirming only **`13.308571 USDC`** remains in the bonding curve vault.

## Companion Handle Token Check

Queried `https://lite-api.jup.ag/tokens/v2/search` on `2026-12-06` and re-checked with `@core.aeternum`, `aeternumcouncil`, `7A-15`/`7A-16`, and **`Azrael`** terms on `2026-12-07T10:10Z` and `2026-12-10T14:04–14:14Z` (`0` new DexScreener campaign pairs as well):

| Query | Matches |
| --- | --- |
| `arcana.aeternum` | `1` (`EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon`) |
| `initium.aeternum` | `0` |
| `codex.aeternum` | `0` |
| `core.aeternum` / `coreaeternum` / `core aeternum` / `aeternum core` | `0` *(re-checked `2026-12-10`)* |
| `aeternumcouncil` | `0` *(re-checked `2026-12-10`)* |
| `azrael.aeternum` / `azrael aeternum` / `protocol azrael` / `7A-15` / `7A-16` | `0` *(checked `2026-12-10`)* |
| `aeternumsecret` | `0` |

## Why This Looks Unofficial

1. **Shared launchpad factory:** The `...moon` suffix and deployer address `14ZmvqkfaLktiWh2S7efeNpzQqQZ5RxxEae3ufepjiyp` represent the shared Moonshot / Meteora DBC factory (`176,975` unrelated tokens launched at baseline, only `92` migrated). Anyone can create a token there for a nominal fee.
2. **Inactive & steadily draining:** Minted right as `@arcana.aeternum` gained traction on Nov 29, received only `5` follow-up transactions over ~`28.5` hours, went completely dormant for nearly `7` days, and has since seen only two small retail full exits (`$4.43` on Dec 7 and `$13.92` on Dec 10 — `8` lifetime txs total).
3. **Near-zero real capital:** Only **`13.31 USDC`** real curve liquidity remains across **`4`** remaining holders (`0.2605%` held outside the bonding curve vault `997,395,122 / 1,000,000,000`); the `~$5,039` FDV simply reflects the unbonded Moonshot starting curve valuation.
4. **Zero official promotion:** None of the TikTok accounts (`@arcana`, `@initium`, `@codex`, `@core`) nor `t.me/aeternumsecret` Posts 1–3 reference this contract address.

## Reproduction

Run the read-only snapshot script from the repository root:

```powershell
python tools\solana_token_check.py
```
