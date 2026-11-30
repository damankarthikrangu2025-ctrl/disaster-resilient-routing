import math

from experiments.scenarios import SCENARIOS
from experiments.metrics import compute_metrics


def msg(i, priority):
    return {"id": i, "source": 0, "dest": 1, "priority": priority, "time": i}


def res(success, delay, energy, hops=1):
    return {"success": success, "delay": delay, "energy": energy, "hops": hops}


def same(a, b):
    return math.isclose(a, b, abs_tol=1e-9)


# scenarios
assert set(SCENARIOS) == {"normal", "moderate", "severe", "high_mobility",
                          "low_battery", "high_traffic"}
keys = {"n_nodes", "fail_fraction", "mobility_range", "battery_range", "n_messages"}
assert all(set(v) == keys for v in SCENARIOS.values())
assert [SCENARIOS[k]["fail_fraction"] for k in ("normal", "moderate", "severe")] == [0.05, 0.30, 0.50]
assert SCENARIOS["high_mobility"]["mobility_range"] == (8, 20)
assert SCENARIOS["low_battery"]["battery_range"] == (10, 40)
assert SCENARIOS["high_traffic"]["n_messages"] == 200
print("Scenarios: OK")

# case 1: mixed results
msgs = [msg(0, "high"), msg(1, "high"), msg(2, "medium"), msg(3, "low")]
rs = [res(True, 3.0, 1.5, 3), res(False, 0.0, 0.5), res(True, 5.0, 2.5, 5), res(False, 0.0, 1.0)]
m = compute_metrics(rs, msgs)
print("Mixed:", m)
assert same(m["delivery_ratio"], 0.5)
assert same(m["avg_delay"], 4.0)
assert same(m["total_energy"], 5.5)
assert same(m["critical_delivery_ratio"], 0.5)

# case 2: zero successes
msgs = [msg(0, "high"), msg(1, "low"), msg(2, "medium")]
rs = [res(False, 0.0, 0.5), res(False, 0.0, 0.0, 0), res(False, 0.0, 1.0)]
m = compute_metrics(rs, msgs)
print("Zero successes:", m)
assert same(m["delivery_ratio"], 0.0)
assert same(m["avg_delay"], 0.0)
assert same(m["total_energy"], 1.5)
assert same(m["critical_delivery_ratio"], 0.0)

# case 3: no high priority messages
msgs = [msg(0, "low"), msg(1, "medium")]
rs = [res(True, 2.0, 1.0, 2), res(True, 4.0, 2.0, 4)]
m = compute_metrics(rs, msgs)
print("No high priority:", m)
assert same(m["delivery_ratio"], 1.0)
assert same(m["avg_delay"], 3.0)
assert same(m["total_energy"], 3.0)
assert math.isnan(m["critical_delivery_ratio"])

# case 4: empty lists
m = compute_metrics([], [])
print("Empty:", m)
assert same(m["delivery_ratio"], 0.0) and same(m["avg_delay"], 0.0)
assert same(m["total_energy"], 0.0) and math.isnan(m["critical_delivery_ratio"])

# case 5: lengths differ
try:
    compute_metrics([res(True, 1.0, 0.5)], [])
    raise AssertionError("expected ValueError")
except ValueError as e:
    print("Length mismatch raises ValueError: OK")

print("All metric checks passed")