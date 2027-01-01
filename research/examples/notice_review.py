"""Fictional museum exercises. No messages are sent. Python 3.10 or later.

Times are minutes after 09:00 on a shared clock. Simultaneous withdrawals
and pauses take effect first. None for a receipt means unavailable, while
an empty receipt history is a verified zero. Each row is a separate scenario.
"""
from typing import NamedTuple


class Dispatch(NamedTuple):
    name: str
    withdrawn: int | None
    attempts: tuple[int, ...]
    received: int | None


# FID-069. Revision 3, approved and queued at minute 0.
DISPATCHES = (
    Dispatch("current", None, (4,), 1),
    Dispatch("before first dispatch", 3, (4,), 0),
    Dispatch("after first dispatch", 5, (4, 6), 1),
    Dispatch("retry while current", None, (4, 6), 1),
    Dispatch("receipt missing", None, (4,), None),
)


def dispatch_count(case, *, recheck, deduplicate):
    """Potential dispatches, independent of receipt. Each allowed send commits."""
    allowed = sum(
        not recheck or case.withdrawn is None or minute < case.withdrawn
        for minute in case.attempts
    )
    return min(allowed, 1) if deduplicate else allowed


def scoped_counts(queues, *, stop_every_list):
    """One revision, independently authorized lists, optional blanket stop."""
    earliest = min((q.withdrawn for q in queues.values() if q.withdrawn is not None),
                   default=None)
    return {
        name: dispatch_count(q._replace(withdrawn=earliest) if stop_every_list else q,
                             recheck=True, deduplicate=True)
        for name, q in queues.items()
    }


class Pause(NamedTuple):
    record: str
    paused: int | None
    blocked: bool | None
    receipts: tuple[int, ...] | None


# FID-121. Every summary says "passed". Pause requested at minute 0.
# The only early attempt is at minute 4. Approval returns at minute 10.
PAUSES = (
    Pause("A", 1, True, (12,)),
    Pause("B", 6, False, (4,)),
    Pause("C", None, None, None),
    Pause("D", 1, True, (12,)),  # A with a different report typeface.
)


def assess_pause(case):
    """Require timely activation, a blocked attempt AND no early receipt.

    Use only authenticated records for this event. A single known failure
    contradicts the combined claim even when another record is missing.
    """
    late = case.paused is not None and case.paused > 4
    early = case.receipts is not None and any(t < 10 for t in case.receipts)
    if late or case.blocked is False or early:
        return "contradicted"
    if case.paused is None or case.blocked is None or case.receipts is None:
        return "unresolved"
    return "supported"


def retest(verdict, *, change):
    """Decide what the existing trace can support for the next release."""
    if verdict not in {"supported", "contradicted", "unresolved"}:
        raise ValueError("Unknown trace verdict")
    if change == "policy":
        return "revise expected outcome, then retest affected cases"
    if change == "gate":
        return "retest the changed gate"
    if change not in {"none", "typeface"}:
        raise ValueError("Unclassified change requires review")
    return {
        "supported": "reuse this trace",
        "contradicted": "hold, correct and retest",
        "unresolved": "recover records or retest for current behavior only",
    }[verdict]


if __name__ == "__main__":
    print("FID-069 | Potential dispatches and independent receipt counts")
    print(f"{'Case':26} {'Queue only':>11} {'Recheck':>9} {'+ dedup':>9} {'Received':>10}")
    for case in DISPATCHES:
        counts = [dispatch_count(case, recheck=r, deduplicate=d)
                  for r, d in [(False, False), (True, False), (True, True)]]
        received = "unknown" if case.received is None else case.received
        print(f"{case.name:26} {counts[0]:11} {counts[1]:9} {counts[2]:9} {received:>10}")
    lists = {"A": DISPATCHES[1], "B": DISPATCHES[0]}
    print("Withdraw A only:", scoped_counts(lists, stop_every_list=False))
    print("Stop all lists: ", scoped_counts(lists, stop_every_list=True))

    print("\nFID-121 | All summaries say 'passed'")
    for trace in PAUSES:
        verdict = assess_pause(trace)
        change = "typeface" if trace.record == "D" else "none"
        print(trace.record, verdict, "->", retest(verdict, change=change))
    for change in ("gate", "policy"):
        print("A after", change, "change ->", retest(assess_pause(PAUSES[0]), change=change))
