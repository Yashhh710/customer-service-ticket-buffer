"""Test cases (expected results checked by hand) and the benchmark."""
import time
from queues import QUEUES

# ops: "e:A" = enqueue A, "d" = dequeue.  expected: enqueue -> True/False, dequeue -> value/None
TESTS = [
    ("Basic FIFO order",            3, ["e:A", "e:B", "d", "d"],                       [True, True, "A", "B"]),
    ("Underflow on empty queue",    2, ["d"],                                          [None]),
    ("Overflow on full queue",      2, ["e:A", "e:B", "e:C"],                          [True, True, False]),
    ("Capacity one",                1, ["e:A", "e:B", "d", "e:B", "d"],                [True, False, "A", True, "B"]),
    ("Wraparound",                  3, ["e:A", "e:B", "e:C", "d", "e:D", "d", "d", "d", "d"],
                                       [True, True, True, "A", True, "B", "C", "D", None]),
    ("Repeated enqueue/dequeue",    2, ["e:A", "d", "e:B", "d", "e:C", "d"],           [True, "A", True, "B", True, "C"]),
    ("Fill, empty, reuse",          2, ["e:A", "e:B", "d", "d", "e:C", "d"],           [True, True, "A", "B", True, "C"]),
    ("Dequeue after emptied",       1, ["e:A", "d", "d"],                              [True, "A", None]),
    ("Overflow keeps data safe",    2, ["e:A", "e:B", "e:C", "d", "d"],                [True, True, False, "A", "B"]),
    ("Interleaved with overflow",   3, ["e:A", "e:B", "d", "e:C", "e:D", "e:E", "d"],  [True, True, "A", True, True, False, "B"]),
    ("Order kept across two wraps", 2, ["e:A", "e:B", "d", "e:C", "d", "e:D", "d", "e:E", "d", "d"],
                                       [True, True, "A", True, "B", True, "C", True, "D", "E"]),
    ("Invalid capacity (0)",        0, [],                                             "ValueError"),
]


def run_ops(q, ops):
    results = []
    for op in ops:
        if op == "d":
            results.append(q.dequeue())
        else:
            results.append(q.enqueue(op.split(":", 1)[1]))
    return results


def run_tests():
    rows = []
    for name, cap, ops, expected in TESTS:
        row = {"name": name, "capacity": cap, "ops": " ".join(ops) or "-", "expected": str(expected), "results": {}}
        for key, cls in QUEUES.items():
            try:
                got = run_ops(cls(cap), ops)
            except ValueError:
                got = "ValueError"
            row["results"][key] = {"got": str(got), "pass": got == expected}
        rows.append(row)
    return rows


def run_benchmark(sizes=(500, 1000, 2000, 4000)):
    """Fill a queue with n tickets, then dequeue all of them. Record time and moves."""
    rows = []
    for n in sizes:
        row = {"n": n}
        for key, cls in QUEUES.items():
            q = cls(n)
            for i in range(n):
                q.enqueue(i)
            q.moves = 0
            start = time.perf_counter()
            for _ in range(n):
                q.dequeue()
            row[key] = {"ms": round((time.perf_counter() - start) * 1000, 3), "moves": q.moves}
        rows.append(row)
    return rows


def demo(capacity, ops):
    """Run the same operations on all three queues (used by the web page)."""
    out = {}
    for key, cls in QUEUES.items():
        q = cls(capacity)
        results = run_ops(q, ops)
        out[key] = {"name": cls.name, "view": q.view(), "size": q.size, "moves": q.moves,
                    "last": results[-1] if results else None,
                    "front": getattr(q, "front", None)}
    return out


if __name__ == "__main__":
    for r in run_tests():
        print(r["name"], {k: v["pass"] for k, v in r["results"].items()})
    for r in run_benchmark():
        print(r)
