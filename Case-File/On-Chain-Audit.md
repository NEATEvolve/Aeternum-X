# On-Chain Audit — Unofficial `ARCANA` Solana Token

Snapshot verified: **2026-12-06** (Solana mainnet slot `478250758`); deltas updated **2026-12-07 (`10:09–10:10 UTC`)** (tx #7 at slot `478448806`), **2026-12-10 (`14:04 UTC`)** (slot `479826500`; tx #8 at slot `479738860`), and **2026-12-11 (`11:45 UTC`)** (slot `480190379`; `0` new txs; formally disavowed by Telegram Post 4; [2026-12-11 OSINT](../Evidence/OSINT-And-Radar/2026-12-11/README.md))  
Status: `VERIFIED`

## Bottom Line

A Solana token named **`Arcana.Aeternum` (`ARCANA`)** exists on-chain, and **both live RPC forensics and an explicit official Telegram disclaimer confirm it is an unrelated third-party ticker-squat** created on DEXScreener's Moonshot launchpad rather than an official creator-backed launch. On **`2026-12-10T14:23:43Z`**, `t.me/aeternumsecret` published **Post 4 (`id=12`, `OFFICIAL DISCLAIMER`)** formally disavowing all cryptocurrencies, crypto coins, tokens, NFTs, investment schemes, and financial projects. On-chain, following two retail full exits — `$4.43` on Dec 7 (tx #7) and `$13.92` on Dec 10 `08:51:28Z` (tx #8) — the token recorded **`0` new transactions** through `2026-12-11T11:45:29Z` (`8` lifetime txs, **`4` holders**, **`13.308571 USDC`** curve vault), causing both DexScreener (`[]`) and Jupiter (`usdPrice`/`mcap`/`liquidity` = `null`) to clear their stale cached readouts after `>24 h` of inactivity.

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
| **Holder Count** | **`4` wallets** *(unchanged on Dec 11 `11:45Z`; down from `5` on Dec 7 and `6` on Dec 6; `0.2605%` actual outside-curve balance)* | Jupiter Lite API & Solana RPC (`2026-12-11T11:45Z`) |
| **Price / FDV / MCap** | **`null` / cleared after `>24 h` inactivity** *(last trade tx #8 at `$0.000005039` / `$5,038.95` unbonded curve)* | Jupiter Lite API (`2026-12-11T11:45Z`) |
| **Curve USDC Reserve (RPC)** | **`13.308571 USDC`** *(unchanged since Dec 10 tx #8; Jupiter cleared its stale Dec 10 `$27.04` liquidity readout to `null`)* | Authoritative Solana RPC (`2026-12-11T11:45Z`) |
| **Organic Score** | `0` (`low`) | Jupiter Lite API |
| **DexScreener Pairs** | **`0` active pairs (`[]`)** *(aged out after `>24 h` inactivity; previously `1` unbonded `meteoradbc` pair `EMtgGErzCbYxBPedzmGG6KWEa4dG2SetzsrPxEtsveZi`)* | `api.dexscreener.com` (`2026-12-11T11:45Z`) |
| **24h Activity (Jupiter)** | `null` / zero trades (`updated_at: 0001-01-01T00:00:00Z`) | Jupiter Lite API (`2026-12-11T11:45Z`) |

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

### `2026-12-11` Dormancy Check & Formal Telegram Post 4 Disavowal (`VERIFIED`)

- **Zero new on-chain activity (`2026-12-11T11:45:29Z`, slot `480190379`):** Authoritative Solana RPC (`getSignaturesForAddress`; verbatim log [solana_token_check_2026-12-11.txt](../Evidence/OSINT-And-Radar/2026-12-11/solana_token_check_2026-12-11.txt)) confirms **`0` new transactions** since tx #8 (`2026-12-10T08:51:28Z`), leaving **`8` lifetime transactions**, **`4` holders**, and **`13.308571 USDC`** in the Meteora DBC vault unchanged. After `>24 h` of zero trades, DexScreener returned an empty array `[]` and Jupiter Lite API cleared its stale cached market metrics (`usdPrice = null`, `mcap = null`, `liquidity = null`, `updated_at = 0001-01-01T00:00:00Z`), resolving Dec 10's stale `$27.04` liquidity display.
- **Formal written disavowal (`t.me/aeternumsecret` Post 4, `id=12`, `2026-12-10T14:23:43Z`):** Published `9 m 43 s` after our Dec 10 sweep, **`OFFICIAL DISCLAIMER`** ([redacted screenshot](../Evidence/OSINT-And-Radar/2026-12-11/01_telegram_posts_4_and_5_2026-12-10.png)) explicitly states: *"This invitation, and any invitation issued through or connected to this page, is **not affiliated with any cryptocurrency, crypto coin, token, NFT, investment scheme, or financial project.** ... Official communications will never require the purchase or promotion of any cryptocurrency as a condition of entry."*

## Companion Handle Token Check

Queried `https://lite-api.jup.ag/tokens/v2/search` on `2026-12-06` and re-checked with `@core.aeternum`, `aeternumcouncil`, `7A-15`/`7A-16`, **`Azrael`**, and **`Transmission 001` / Post 5** terms through `2026-12-11T11:45Z` (`0` new DexScreener campaign pairs as well):

| Query | Matches |
| --- | --- |
| `arcana.aeternum` | `1` (`EQZnKtDjDEjPDm98W7cW11mTojv2tiaW21hY35Ktmoon` — disavowed by Telegram Post 4) |
| `initium.aeternum` | `0` |
| `codex.aeternum` | `0` |
| `core.aeternum` / `coreaeternum` / `core aeternum` / `aeternum core` | `0` *(re-checked `2026-12-11`)* |
| `aeternumcouncil` | `0` *(re-checked `2026-12-10`)* |
| `azrael.aeternum` / `azrael aeternum` / `protocol azrael` / `codename azrael` / `codenameazrael` / `7A-15` / `7A-16` | `0` *(checked `2026-12-10`–`11`)* |
| `aeternumsecret` / `transmission001` / `lightbringeraeternum` | `0` *(checked `2026-12-11`)* |

## Why This Looks Unofficial

1. **Shared launchpad factory:** The `...moon` suffix and deployer address `14ZmvqkfaLktiWh2S7efeNpzQqQZ5RxxEae3ufepjiyp` represent the shared Moonshot / Meteora DBC factory (`176,975` unrelated tokens launched at baseline, only `92` migrated). Anyone can create a token there for a nominal fee.
2. **Inactive & steadily draining:** Minted right as `@arcana.aeternum` gained traction on Nov 29, received only `5` follow-up transactions over ~`28.5` hours, went completely dormant for nearly `7` days, logged only two small retail full exits (`$4.43` on Dec 7 and `$13.92` on Dec 10 — `8` lifetime txs total), and saw `0` trades on Dec 11 (clearing DexScreener & Jupiter caches).
3. **Near-zero real capital:** Only **`13.308571 USDC`** real curve liquidity remains across **`4`** remaining holders (`0.2605%` held outside the bonding curve vault `997,395,122 / 1,000,000,000`).
4. **Formally disavowed in writing:** None of the TikTok accounts (`@arcana`, `@initium`, `@codex`, `@core`) reference this contract address, and `t.me/aeternumsecret` **Post 4 (`OFFICIAL DISCLAIMER`, `2026-12-10T14:23:43Z`)** explicitly disavows all cryptocurrencies, tokens, NFTs, investment schemes, and financial projects as fraudulent.

## Reproduction

Run the read-only snapshot script from the repository root:

```powershell
python tools\solana_token_check.py
```
