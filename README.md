# Research Handoff Replay

**The source was ready. Why did the brief still arrive late, or not arrive at all?**

I build a personal A-share research workflow with separate roles for collection, analysis, and delivery checks. I have seen source material become available before the brief arrived, and some briefs did not arrive. The question is whether an event-triggered handoff reduces avoidable delay without making the verification worse. I have been trying Grok; a live Grok Bot integration is the next experiment, not a result claimed here.

## Run the offline proof

```sh
python3 replay.py
```

No packages, accounts, keys, network calls, or private inputs. This fixture models fixed processing times, no startup or queue contention, and a five-minute polling grid; it is not a measurement of Grok latency. The labels and source URLs are supplied as fixture data. The replay tests how they are handled, not whether code can infer meaning from raw text.

| Public evidence available by cutoff | Expected result |
|---|---|
| Before November 30: [Huawei Cloud's September announcement](https://www.huaweicloud.com/news/2026/20260918105927245.html) | Overseas commercial launch was scheduled; rollout not yet evidenced. |
| November 30: [Huawei Cloud's availability announcement](https://www.huaweicloud.com/partners/support/news/latestnews/20261130.html) | Huawei Cloud reports commercial availability on the scheduled date. This is not independent proof of deployments, customer orders or revenue. |

The run rejects a duplicate and an older revision, abstains on missing evidence, flags a timed-out run and replaces a brief with its newer revision. It also includes an arrival exactly on the polling boundary, where the modeled start times tie. Both paths produce the same final briefs. In this synthetic batch, median ready-to-delivery is 18 seconds for the event model and 167 seconds for polling; neither number is a live benchmark.

## First week with Grok Bot

1. **Timing test.** Feed the same public packets to [Grok Bot's webhook routine](https://docs.grok.com/grok-bot/routine-triggers) and a five-minute polling baseline, with the same verification instructions. A source collector emits `source.ready` with an ID, revision and source timestamp; a verifier returns a cited classification; a lead Bot delivers a single brief. Log ready, accepted, started, verified and delivered separately. A webhook response is not a delivery receipt. A deadline check flags missing completion even when the request was accepted.
2. **Content test.** Give a Bot and a date-and-source baseline the same small, pre-labeled packets without revealing the labels. Include newly announced plans, company-reported availability, stale or undated reposts, and incomplete evidence. Compare correct cited labels, unsupported claims, and correct abstentions. This tests what Grok adds separately from what event triggering adds.
3. **Decision.** Keep the live workflow unchanged until a parallel run shows timely, valid briefs without more misses or duplicate delivery. Share redacted timings and reproducible failure cases with the Grok team. No company data, private account data, or trading permissions are required.
