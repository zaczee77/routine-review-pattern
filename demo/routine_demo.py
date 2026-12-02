"""Reference demo: a small routine billing review helper.

Every sample identifier and value in this file is invented.
The demo models one idea behind leanx: routine billing review is run
as a guided worklist, where each item is checked on the same three
facts and ends in a clear state, ready, flagged, or waiting for a
person or for information. Records stay in the pharmacy approved
system of record. This demo only tracks invented item identifiers
in memory. It is not the leanx product and it calls no network.
"""


class RoutineReviewQueue:
    def __init__(self):
        self.items = []
        self.results = {}
        self.rejected = []

    def add_items(self, items):
        for item in items:
            item_id = item.get("id", "")
            if not item_id or not str(item_id).strip():
                self.rejected.append("missing identifier")
                continue
            if item_id in self.results or any(
                existing["id"] == item_id for existing in self.items
            ):
                self.rejected.append("duplicate item")
                continue
            self.items.append(item)

    def route_all(self):
        for item in self.items:
            item_id = item["id"]
            has_code = item.get("has_code")
            amount_ok = item.get("amount_ok")
            info_complete = item.get("info_complete")
            if info_complete is not True:
                outcome = "waiting"
            elif has_code is True and amount_ok is True:
                outcome = "ready"
            else:
                outcome = "flagged"
            self.results[item_id] = outcome
        return self.results

    def count(self, outcome):
        return sum(1 for value in self.results.values() if value == outcome)


SAMPLE_ITEMS = [
    {"id": "B001", "has_code": True, "amount_ok": True, "info_complete": True},
    {"id": "B002", "has_code": True, "amount_ok": False, "info_complete": True},
    {"id": "B003", "has_code": False, "amount_ok": True, "info_complete": True},
    {"id": "B004", "has_code": True, "amount_ok": True, "info_complete": False},
    {"id": "B005", "has_code": False, "amount_ok": False, "info_complete": True},
    {"id": "B006", "has_code": True, "amount_ok": True, "info_complete": True},
    {"id": "B002", "has_code": True, "amount_ok": False, "info_complete": True},
    {"id": "", "has_code": True, "amount_ok": True, "info_complete": True},
]


def main():
    received = len(SAMPLE_ITEMS)
    queue = RoutineReviewQueue()
    queue.add_items(SAMPLE_ITEMS)
    accepted = len(queue.items)
    results = queue.route_all()

    reasons = []
    for reason in queue.rejected:
        if reason not in reasons:
            reasons.append(reason)

    print("Items received: %d" % received)
    print("Items accepted: %d" % accepted)
    print("Ready: %d" % queue.count("ready"))
    print("Flagged: %d" % queue.count("flagged"))
    print("Waiting: %d" % queue.count("waiting"))
    print("Rejection reasons: %s" % ", ".join(reasons))
    for item_id in sorted(results):
        print("%s: %s" % (item_id, results[item_id]))

    assert received == 8
    assert accepted == 6
    assert queue.count("ready") == 2
    assert queue.count("flagged") == 3
    assert queue.count("waiting") == 1
    assert results["B001"] == "ready"
    assert results["B002"] == "flagged"
    assert results["B003"] == "flagged"
    assert results["B004"] == "waiting"
    assert results["B005"] == "flagged"
    assert results["B006"] == "ready"
    assert "duplicate item" in reasons
    assert "missing identifier" in reasons
    print("All checks passed.")


if __name__ == "__main__":
    main()
