from config import DEFAULT_N_NODES, DEFAULT_MOBILITY_RANGE, DEFAULT_BATTERY_RANGE

SCENARIOS = {
    # light damage, the easy case
    "normal": {"n_nodes": DEFAULT_N_NODES, "fail_fraction": 0.05,
               "mobility_range": DEFAULT_MOBILITY_RANGE,
               "battery_range": DEFAULT_BATTERY_RANGE, "n_messages": 50},
    # a third of the nodes are dead at the start
    "moderate": {"n_nodes": DEFAULT_N_NODES, "fail_fraction": 0.30,
                 "mobility_range": DEFAULT_MOBILITY_RANGE,
                 "battery_range": DEFAULT_BATTERY_RANGE, "n_messages": 50},
    # half the nodes are dead, the network is sparse and may split
    "severe": {"n_nodes": DEFAULT_N_NODES, "fail_fraction": 0.50,
               "mobility_range": DEFAULT_MOBILITY_RANGE,
               "battery_range": DEFAULT_BATTERY_RANGE, "n_messages": 50},
    # fast moving nodes, so links break often
    "high_mobility": {"n_nodes": DEFAULT_N_NODES, "fail_fraction": 0.05,
                      "mobility_range": (8, 20),
                      "battery_range": DEFAULT_BATTERY_RANGE, "n_messages": 50},
    # weak batteries, so nodes die during the run
    "low_battery": {"n_nodes": DEFAULT_N_NODES, "fail_fraction": 0.05,
                    "mobility_range": DEFAULT_MOBILITY_RANGE,
                    "battery_range": (10, 40), "n_messages": 50},
    # many messages, so relays drain faster
    "high_traffic": {"n_nodes": DEFAULT_N_NODES, "fail_fraction": 0.05,
                     "mobility_range": DEFAULT_MOBILITY_RANGE,
                     "battery_range": DEFAULT_BATTERY_RANGE, "n_messages": 200},
}