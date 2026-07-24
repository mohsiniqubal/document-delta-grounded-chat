class EvaluationMetrics:

    def evaluate(self, predicted, ground_truth):

        predicted_set = set()

        for item in predicted:

            predicted_set.add(
                (
                    item.get("type"),
                    item.get("page"),
                    item.get("text", ""),
                    item.get("old_text", ""),
                    item.get("new_text", "")
                )
            )

        truth_set = set()

        for item in ground_truth:

            truth_set.add(
                (
                    item.get("type"),
                    item.get("page"),
                    item.get("text", ""),
                    item.get("old_text", ""),
                    item.get("new_text", "")
                )
            )

        tp = len(predicted_set & truth_set)
        fp = len(predicted_set - truth_set)
        fn = len(truth_set - predicted_set)

        precision = tp / (tp + fp) if (tp + fp) else 0
        recall = tp / (tp + fn) if (tp + fn) else 0

        if precision + recall == 0:
            f1 = 0
        else:
            f1 = 2 * precision * recall / (precision + recall)

        return {
            "precision": precision,
            "recall": recall,
            "f1": f1
        }