# AI-Driven Predictive Routing for Disaster-Resilient Communication Networks

A Python simulation of a disaster hit network where phones act as relay nodes to pass emergency
messages. Nodes move, drain battery, and fail over time. A Random Forest model predicts each
node's reliability score, and a routing layer uses that score plus message priority to build a
path. We compare this AI weighted routing against Dijkstra and a simplified AODV baseline across
six scenarios, to honestly test if predicting node reliability improves delivery, delay, and
energy use.

Repository: `disaster-resilient-routing`

## Folder Structure

```
project/
  config.py                  shared constants
  simulator/
    network.py               network creation, movement, failures, features, drawing
    messages.py              message generation and sending
  routing/
    dijkstra.py               baseline 1
    aodv_simple.py            baseline 2, reactive, cached
    ai_routing.py             reliability weighted routing, priority, reroute check
    router.py                 single entry point route()
  ml/
    generate_data.py          builds ml/data.csv
    train.py                  trains model, saves ml/model.joblib
    predict.py                predict_reliability, score_graph
  experiments/
    scenarios.py              SCENARIOS dict
    metrics.py                metric functions
    run.py                    runs everything, saves results.csv
    plots.py                  graphs and tables
    results/                  csv and image outputs
  dashboard/
    app.py                    Streamlit app
  tests/                      unit and integration tests
  report/                     report, slide notes, demo script
```

## Install

```
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Mac or Linux
pip install -r requirements.txt
```

## How to Run, In Order

Run every command from the project root.

```
python -m ml.generate_data       # builds ml/data.csv, about 2 to 3 minutes
python -m ml.train                # trains model, saves ml/model.joblib and result images
python -m experiments.run 10      # runs all scenarios and methods for 10 seeds, saves results.csv
python -m experiments.plots       # builds comparison tables and PNG charts
streamlit run dashboard/app.py    # opens the live dashboard in your browser
```

Quick checks while working:

```
python -m tests.test_network
python -m tests.test_messages
python -m tests.test_baselines
python -m tests.test_predict
python -m tests.test_routing
python -m tests.test_integration   # full end to end check, run this last
```

## Where Results Are Saved

- `ml/data.csv`, training data.
- `ml/model.joblib`, trained Random Forest model.
- `experiments/results/results.csv`, raw metrics for every scenario, method, and seed.
- `experiments/results/*.png`, feature importance, confusion matrix, bar charts, resilience chart.

## Tools Used

Python 3.10+, NetworkX, NumPy, pandas, scikit-learn, joblib, matplotlib, Streamlit.

## Team

| Name | Role |
|---|---|
| `Mohammed Ayman` | `25BDE0098` |
| `Daman Karthik` | `25BDE0096` |
| `Sriram Chava` | `25BYB0026` |
| `Sidharth Thavara Sayooj` | `25BDE0097` |

## License

## License

Copyright (c) 2026 Mohammed Ayman,
Daman Karthik, Sriram Chava and
Sidharth Thavara Sayooj.

All Rights Reserved.

See the [LICENSE](LICENSE) file for details.
