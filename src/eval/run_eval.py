import json
import os

from src.eval.metrics import EvaluationMetrics


def load_json(path):

    if not os.path.exists(path):
        return []

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main():

    predicted = load_json("data/outputs/delta_report.json")

    ground_truth = load_json("data/ground_truth.json")

    metrics = EvaluationMetrics()

    result = metrics.evaluate(
        predicted,
        ground_truth
    )

    print("\n========== EVALUATION ==========\n")

    print(f"Predicted Changes : {len(predicted)}")
    print(f"Ground Truth      : {len(ground_truth)}")

    print()

    print(f"Precision : {result['precision']:.3f}")
    print(f"Recall    : {result['recall']:.3f}")
    print(f"F1 Score  : {result['f1']:.3f}")


if __name__ == "__main__":
    main()