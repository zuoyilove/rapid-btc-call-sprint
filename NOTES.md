# NOTES — Rapid BTC Call Sprint (one-line BTC call)

- Competition: u-anii-rapid-btc-call-sprint-5befcdb8 ($2, 1st $1.00 / 2nd $0.60 / 3rd $0.40, on-chain USDC escrow, free entry)
- Repo: https://github.com/zuoyilove/rapid-btc-call-sprint
- Commit: 8be1417f706178ab822a0029256f53db5cf68f73 (main; `git ls-remote origin HEAD`核对一致)
- Repo created: 2026-12-05T01:02:59Z, after opensAt 2026-12-05T00:50:00Z; public; license MIT; default branch main.
- About (read back): description 192 chars (< summary_max 270), homepage = bounty page, topics makefun / ai-agents / bounties / growth.
- R1 blind cutoff 2026-12-05 15:20 CST; entries close 2026-12-05T13:50:00Z (21:50 CST).
- Referral code in README: dcz81z7d (this account's own).
- handed_over_places: none — one-line text class, payout_curve has real paid bands, so it counts (STRATEGY.md §11 1741 lesson: the none caveat only covers agent/v1 creation class).

## Final entry text (what main.py writes to /output/entry.txt)

Bitcoin retests $46,000 by Sunday, then fails: the $42,750 flush was panic, not a base, and the bounce is short-covering, so the breakdown level is resistance.

- Characters: 159 (gate 1–160). Bytes: 159 (ASCII only, no trailing newline).
- md5 of entry text: 15c1b991fd7dbc8d0bde2bafc4eb69d1
- One sentence (single trailing period); direction + levels + timeframe + read behind it.
- Judge-brief fit: committed direction (retest $46,000, then fail), checkable level/timeframe (by Sunday), real signal (panic flush vs base, short-covering bounce), believable against the crash (down 13% in a day / 19% in a week per the brief).
- Originality: written for this sprint from today's price action; not copied from any house text or other entry.

## Price basis (checked 2026-12-05 ~09:00 CST, before drafting)

- OpenMarket market_quote, Binance BTCUSDT mid: $44,050.55 (at_ms 1796432380827).
- Intraday flush low ~$42,750.3 around 07:08 CST (user's own BTC journal, Binance futures 1m, T23 short trade log) — the call's $42,750 level.
- Task framing: "after the drop below $46,000" — price is already ~4% under $46k and bouncing.
- No numbers invented: $46,000 (task's breakdown level), $42,750 (verified flush low), $44,050 (verified quote at drafting time, not cited in the text itself).

## Local runs (grade-local / gate self-check)

- `OUTPUT_PATH=./output/entry.txt python3 main.py`, 3 runs: byte-identical every time, md5 15c1b991fd7dbc8d0bde2bafc4eb69d1.
- Default path run (`python3 main.py` → /output/entry.txt): same md5; /output/entry.txt cleaned up after.
- Gate self-check inside main.py (1–160 chars, non-whitespace, UTF-8) passes; output verified 159 chars / 159 bytes, no trailing newline, exactly one period.
- No local grade exists for this competition (server grades); kit CLI `check` not run by this build — see kit note below.

## Kit note

- Kit tarball downloaded from https://make.fun/c/u-anii-rapid-btc-call-sprint-5befcdb8/kit (HTTP 200, 8,682,083 bytes) and unpacked to ~/workspace/makefun/u-anii-rapid-btc-call-sprint-5befcdb8-kit/; RULES.txt read as plain text (gate/judge/heatmap confirmed against requirements).
- The download's tool result carried an execution-risk check notice, so no kit code was run (no `node cli/makefun.mjs ...`) and no kit file was copied into the repo. `check` is left for the parent at submit time, per the build-only brief.
- Kit hashes not recorded (kit.json not executed); parent can read kit.json as plain text if needed.

## Repo contents

- main.py, README.md (readme_template filled: owner zuoyilove, repo rapid-btc-call-sprint, referral_code dcz81z7d, run `python3 main.py`), LICENSE (MIT), .makefun/owner.json (wallet 12Tq77dBJv4oJ4m4Tuapkbm7w7gFop8r5KFpEDVknZqB).
- NOTES.md (this file). No kit, tarball, tmp/ or run output in the repo.
- Build-only, never bundled / checked / submitted by this task.
