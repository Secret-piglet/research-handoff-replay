# Market Sentiment Flow
**A working research workflow for China's A-share market: write the next-session plan, revise it as evidence changes, and audit what actually reached the reader.**

## What I've already built

This is my personal research project. I design the scenario rules, handoffs between specialist roles, and delivery checks. It produces a versioned daily plan, five-minute market briefs during the session, and a post-close evidence and delivery review. The plan keeps index conditions separate from short-term leadership and sector participation. It records what would upgrade or invalidate each scenario; it does not place trades.

```text
Public releases + market snapshots + source transcripts
      → specialist review → overnight plan and morning update
      → intraday revisions → one delivery channel → close review
                                      ↘ delivery audit: ready / sent / missing
```

## One documented session: December 4, 2026

A domestic-compute stock rallied hard in a weak market. Did it lead a broad recovery, or did strength stop at a few familiar names? The research reports changed their answer as evidence arrived. This is an edited reconstruction of one real session, not a retrospective trading signal.

| Snapshot / stage (Beijing) | What the workflow actually produced |
| --- | --- |
| Previous evening → pre-open | The first plan ranked five scenarios and required more than one name to confirm sector breadth. The pre-open revision moved two subjective points from low-position compute follow-through to digital/quantum security after reviewing overnight evidence. These were working scenario weights, not calibrated probabilities. |
| 13:25 snapshot, sent 13:26:51 | Talkweb (002261) was at CNY 32.09. The brief specified CNY 32.15 as a level to watch **before** a confirmed move and required follow-through from peers to interpret it as more than an isolated advance. |
| 14:15 snapshot; brief sent at 14:17:02 | Talkweb was at CNY 33.54, above the earlier threshold and the prior-day high of CNY 32.50. The brief raised the front-row-strength scenario from 27% to 31% while broad weakness remained first. Nearby leaders responded, but follow-through among lower-position names and the broad index remained limited. |
| 14:45 snapshot; brief sent at 14:49:09 | Talkweb was back at CNY 32.03, its peer Digital China faded from an intraday snapshot of +5.05% to +2.72%, and index breadth deteriorated. The brief cut front-row strength back to 26%, treating the move as a limited rebound, without treating a single strong stock as a market reversal. |
| Close | Talkweb closed at CNY 32.36 (+4.79%), even as the Shenzhen Component fell 3.03% and ChiNext fell 4.48%. These are [publicly checkable closing figures](https://finance.eastmoney.com/a/202612043947741768.html). They are not evidence of trading returns or causality. |

**What did not work:** In the 14:15–14:45 window, 2 of 7 planned five-minute briefs were visible in the delivery record. The five slots from 14:20 to 14:40 were not sent individually before the catch-up brief, although the upstream snapshots were archived. The brief for the 14:45 snapshot was sent at 14:49:09, 4 minutes and 9 seconds after the snapshot slot. That is not a source-ready-to-delivery measurement. The cause within the handoff remains unproven. This is one window, not a system-wide reliability rate.

**Original brief excerpt, sent 13:26:51 Beijing:** 现在我更看重它怎么过 32.15，不是非等回踩。若它主动过位，同时华胜维持强度、华为算力同组有响应，就说明拓维不只是被前排带着走。 The 14:10 snapshot was still at 32.13; the later brief was the first above-threshold snapshot shown here. Applicant transcription from a private delivery record; the timestamp is also transcribed. The original chat is not published.

## Proposed multi-agent architecture

A **source collector** packages a public original link, source time, item ID and revision. A **verifier** wakes on a source-ready webhook and returns cited findings or an explicit gap. A **lead Bot** publishes one brief and captures a delivery receipt. A separate **watchdog** checks expected slots against receipts so that an accepted webhook with no delivered brief remains an exception. This is a separate public-source pilot, not a change to the working Dot workflow.

## Why I want to try the latest Grok Bot features

I currently run this workflow with ChatGPT Dot as the main entry point. Dot is useful for following the market from one conversation, but for this project the handoffs are the weakest part. The data can be ready while the brief is still missing, and recovering it can mean checking several agent threads to find out who has the latest result. At times I have had to ask why a brief hasn't arrived. More agents don't help if I become the person who has to coordinate them.

I bought Grok Bot on Black Friday and have been testing it on other personal projects. It has not taken over Market Sentiment Flow. Three capabilities make this worth testing in daily use:

1. **Event-triggered handoffs.** [Grok Bot routines](https://docs.grok.com/grok-bot/routine-triggers) can start a verification run when a source packet is ready rather than waiting for the next scheduled check.
2. **A lead Bot with specialist Bots.** [Grok Bot's role-based setup](https://docs.grok.com/grok-bot/how-grok-bot-works) lets me test whether one inbox and visible handoffs actually mean less manual chasing.
3. **Built-in access to public X.** [Grok Bot can search public X directly](https://docs.grok.com/grok-bot/troubleshooting#the-x-plugin-is-connected-but-private-x-requests-fail). An original company or researcher post can change what I need to check before the next brief. I want to see whether Grok finds useful originals earlier than my current sources, not whether it produces more headlines. I would log the original publication time, first detection, and first independent confirmation separately. Reposts, stale news and unverified claims do not count. Search and event-triggered handoffs are separate: this does not assume every new post on X automatically wakes the Bot.

## What I would test with Grok Bot

Use a public-only branch. A source-ready event wakes a verifier, a lead Bot returns one sourced brief, and a deadline check flags missing completion. Separately test **event vs polling** on the same inputs and verifier, and **Grok vs a simple source/date rule** on the same blinded evidence packets. Among all expected briefs, count how many are valid and on time, missing, or duplicated; report latency separately for briefs that actually arrive. For a small list of public accounts, also compare time to first verified discovery, additional verified items, and false or stale alerts. Track how often I have to intervene and whether the lead Bot can identify the stuck step. In the pilot, “on time” means within three minutes of the planned slot. Keep polling unless event wake improves on-time share without adding misses or duplicates. I would send the Grok team redacted examples with event, run, and delivery timestamps, including a case where an event is accepted but no brief arrives. If the new setup only wakes faster and still needs the same manual chasing, I would report that too.

The [existing offline replay](./replay.py) is a small, runnable appendix for duplicates, late revisions, and missing completion. It is not this project's main result and does not claim a live Grok integration.


### Replay the failure

```sh
python3 replay.py
```

Example for the proposed pilot: duplicate revision 2, then supply stale revision 1 for the same item. If the accepted run has no delivery receipt by three minutes after the slot, the monitor must flag one missing brief. Before retrying the same item and revision, verify it was not delivered. If delivery remains ambiguous, ask for review rather than resending blindly. The offline script exercises duplicate, stale, and missing-completion paths; the live retry and receipt wiring have not been deployed.
