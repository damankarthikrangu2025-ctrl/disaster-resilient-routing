def compute_metrics(results, messages):
    if len(results) != len(messages):  # lists must line up one to one
        raise ValueError(
            f"results ({len(results)}) and messages ({len(messages)}) must have the same length")

    total = len(results)
    successes = [r for r in results if r["success"]]
    delivery_ratio = len(successes) / total if total > 0 else 0.0  # no messages gives 0.0
    avg_delay = (sum(r["delay"] for r in successes) / len(successes)
                 if successes else 0.0)  # successful messages only
    total_energy = float(sum(r["energy"] for r in results))  # all messages count

    high = [r for r, m in zip(results, messages) if m["priority"] == "high"]
    critical = (sum(1 for r in high if r["success"]) / len(high)
                if high else float("nan"))  # nan when there is no high priority message

    return {
        "delivery_ratio": float(delivery_ratio),
        "avg_delay": float(avg_delay),
        "total_energy": total_energy,
        "critical_delivery_ratio": float(critical),
    }