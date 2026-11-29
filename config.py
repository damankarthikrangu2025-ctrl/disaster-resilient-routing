# All shared constants. Import from here, never hardcode.
AREA = 1000                      # side of the square world
COMM_RANGE = 200                 # max distance for a link
DEFAULT_N_NODES = 50
DEFAULT_MOBILITY_RANGE = (0, 10)
DEFAULT_BATTERY_RANGE = (20, 100)
STEP_BATTERY_DRAIN = 0.5         # battery lost by every alive node per step
DEFAULT_FAILURE_PROB = 0.01      # random failure chance per node per step
ENERGY_PER_HOP = 0.5             # battery lost by each sending node per hop
HOP_DELAY = 1.0                  # delay units per hop
PRIORITIES = ("high", "medium", "low")
PRIORITY_PROBS = (0.2, 0.3, 0.5)
METHODS = ("dijkstra", "aodv", "ai")
FEATURES = ["battery", "signal", "mobility", "num_connections",
            "stability", "past_success", "avg_neighbor_distance"]
LOOKAHEAD_N = 10                 # steps looked ahead for the ML label
RELIABLE_MIN_BATTERY = 10        # label: alive and battery above this after LOOKAHEAD_N steps
MESSAGES_PER_STEP = 2            # experiments call step() once every 2 messages
COST_EPS = 0.01
HIGH_MIN_RELIABILITY = 0.6       # high priority ignores nodes scoring below this
REROUTE_THRESHOLD = 0.4          # reroute if a node on the path scores below this
SCORE_REFRESH_EVERY = 3          # ai routing rescoring interval in steps
DATA_PATH = "ml/data.csv"
MODEL_PATH = "ml/model.joblib"
RESULTS_DIR = "experiments/results"

#hi 