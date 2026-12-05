"""Offline, deterministic workflow replay. No network access or Grok calls."""
from datetime import date
from math import ceil
from statistics import median

POLL = 300
DEADLINE = 420
PLAN = (
    date(2026, 9, 18), "announced",
    "https://www.huaweicloud.com/news/2026/20260918105927245.html",
)
ROLLOUT = (
    date(2026, 11, 30), "Huawei reports availability as scheduled",
    "https://www.huaweicloud.com/partners/support/news/latestnews/20261130.html",
)
# (synthetic ready seconds, ID, revision, public evidence cutoff, evidence, modeled service seconds)
EVENTS = [
    (47, "ascend-950", 1, date(2026, 11, 29), (PLAN, ROLLOUT), 18),
    (71, "ascend-950", 1, date(2026, 11, 29), (PLAN, ROLLOUT), 18),
    (93, "missing-evidence", 1, date(2026, 11, 30), (), 5),
    (133, "no-completion", 1, date(2026, 11, 30), (PLAN,), None),
    (151, "ascend-950", 3, date(2026, 11, 30), (PLAN, ROLLOUT), 18),
    (181, "ascend-950", 2, date(2026, 11, 29), (PLAN,), 18),
    (300, "poll-boundary", 1, date(2026, 11, 29), (PLAN,), 18),
]

def verify(cutoff, evidence):
    available = [item for item in evidence if item[0] <= cutoff and item[2]]
    return max(available, default=None)

def replay(mode):
    seen, latest, briefs, records, occupied = set(), {}, {}, [], set()
    for ready, item, rev, cutoff, evidence, service in EVENTS:
        start = ready if mode == "event" else ceil(ready / POLL) * POLL
        occupied.add(start)
        key = item, rev
        done, source = None, None
        if key in seen:
            status = "duplicate"
        elif rev < latest.get(item, 0):
            status = "stale revision"
        else:
            latest[item] = rev
            eligible = verify(cutoff, evidence)
            if not eligible:
                status = "insufficient evidence"
            elif service is None or start + service > ready + DEADLINE:
                status = "no completion by deadline"
            else:
                _, status, source = eligible
                done = start + service
                briefs[item] = rev, status, source
        seen.add(key)
        records.append((item, rev, status, source, ready, start, done))
    empty = sum(t not in occupied for t in range(0, 901, POLL)) if mode == "poll" else 0
    return briefs, records, empty

if __name__ == "__main__":
    event, poll = replay("event"), replay("poll")
    expected = ["announced", "duplicate", "insufficient evidence",
                "no completion by deadline", "Huawei reports availability as scheduled",
                "stale revision", "announced"]
    for label, (briefs, records, empty) in (("event", event), ("five-minute poll", poll)):
        assert [row[2] for row in records] == expected
        assert briefs["ascend-950"] == (3, ROLLOUT[1], ROLLOUT[2])
        assert records[0][3] == PLAN[2]
        assert records[-1][4:7] == (300, 300, 318)
        for item, rev, status, source, ready, start, done in records:
            print(f"{label:16} {item:17} v{rev}  ready={ready:3}s  start={start:3}s "
                  f"delivered={str(done):>4}  {status}")
            if source:
                print(f"  source: {source}")
        delivered = [(s - t, d - t) for _, _, _, _, t, s, d in records if d is not None]
        print(f"{label}: synthetic median wait={median(s for s, _ in delivered):g}s, "
              f"delivery={median(d for _, d in delivered):g}s, empty checks={empty}")
    assert event[0] == poll[0]
