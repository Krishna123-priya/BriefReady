
import json
import re
import urllib.request
import urllib.error
from collections import Counter

DATASET_PATH = "BriefReady_labelled_requests_audited.json"
API_URL = "http://127.0.0.1:8000/analyze"


def normalize(text):
    if not text:
        return ""
    return re.sub(r"\s+", " ", text.lower()).strip()


def match_requirement(gold, predicted):
    """
    Match using evidence first, then requirement wording.
    Returns True when a reasonable text match is found.
    """
    gold_evidence = normalize(gold.get("evidence"))
    pred_evidence = normalize(predicted.get("evidence"))

    if gold_evidence and pred_evidence:
        if gold_evidence == pred_evidence:
            return True

        if gold_evidence in pred_evidence or pred_evidence in gold_evidence:
            return True

    gold_name = normalize(gold.get("requirement"))
    pred_name = normalize(predicted.get("requirement"))

    return (
        gold_name == pred_name
        or gold_name in pred_name
        or pred_name in gold_name
    )


def call_api(request_text):
    body = json.dumps({"request_text": request_text}).encode("utf-8")

    request = urllib.request.Request(
        API_URL,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=120) as response:
        return json.loads(response.read().decode("utf-8"))


def evaluate():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    test_data = [
        item for item in dataset
        if item.get("split") == "test"
    ]

    total = Counter()
    label_counts = Counter()
    results = []

    print(f"\nEvaluating {len(test_data)} held-out requests...\n")

    for item in test_data:
        request_id = item["request_id"]
        original_request = item["original_request"]

        try:
            prediction = call_api(original_request)

        except Exception as error:
            print(f"{request_id}: API ERROR - {error}")
            total["api_errors"] += 1
            continue

        predicted_requirements = prediction.get("requirements", [])
        gold_requirements = item.get("requirements", [])

        used_predictions = set()

        for gold in gold_requirements:
            gold_label = gold.get("gold_label")

            if gold_label == "Missing":
                continue

            matched_index = None

            for index, predicted in enumerate(predicted_requirements):
                if index in used_predictions:
                    continue

                if match_requirement(gold, predicted):
                    matched_index = index
                    break

            if matched_index is None:
                total["unmatched_gold"] += 1
                continue

            used_predictions.add(matched_index)

            predicted_label = predicted_requirements[
                matched_index
            ].get("proposed_label")

            total["matched"] += 1

            if predicted_label == gold_label:
                total["correct"] += 1
            else:
                total["incorrect"] += 1
                print(
                    f"MISMATCH {request_id}: "
                    f"{gold.get('requirement')} | "
                    f"Expected: {gold_label} | "
                    f"Predicted: {predicted_label}"
                )

            label_counts[f"gold_{gold_label}"] += 1
            label_counts[f"pred_{predicted_label}"] += 1

        total["unmatched_predictions"] += (
            len(predicted_requirements) - len(used_predictions)
        )

        # Compare missing decisions separately.
        gold_missing = [
            normalize(req["requirement"])
            for req in gold_requirements
            if req.get("gold_label") == "Missing"
        ]

        predicted_missing = [
            normalize(req.get("requirement", ""))
            for req in prediction.get("missing_requirements", [])
        ]

        for expected in gold_missing:
            if expected in predicted_missing:
                total["missing_correct"] += 1
            else:
                total["missing_missed"] += 1

        for predicted in predicted_missing:
            if predicted not in gold_missing:
                total["missing_extra"] += 1

        results.append({
            "request_id": request_id,
            "extraction_source": prediction.get("extraction_source"),
            "predicted_requirements": len(predicted_requirements),
            "gold_requirements": len(gold_requirements),
            "contradictions_found": len(
                prediction.get("contradictions", [])
            )
        })

        print(
            f"{request_id}: completed "
            f"(source: {prediction.get('extraction_source')})"
        )

    print("\n========== EVALUATION SUMMARY ==========")

    print(f"Requests processed: {len(results)}")
    print(f"API errors: {total['api_errors']}")
    print(f"Matched requirements: {total['matched']}")
    print(f"Correct labels: {total['correct']}")
    print(f"Incorrect labels: {total['incorrect']}")
    print(f"Unmatched gold requirements: {total['unmatched_gold']}")
    print(f"Unmatched predictions: {total['unmatched_predictions']}")

    if total["matched"]:
        accuracy = total["correct"] / total["matched"] * 100
        print(f"\nMatched-label accuracy: {accuracy:.2f}%")

    print("\nMissing-decision evaluation:")
    print(f"Correctly detected: {total['missing_correct']}")
    print(f"Missed: {total['missing_missed']}")
    print(f"Extra: {total['missing_extra']}")

    print("\nLabel counts:")
    for key, value in sorted(label_counts.items()):
        print(f"{key}: {value}")

    with open("evaluation_results.json", "w", encoding="utf-8") as file:
        json.dump(
            {
                "summary": dict(total),
                "label_counts": dict(label_counts),
                "requests": results
            },
            file,
            indent=4
        )

    print("\nDetailed results saved to evaluation_results.json")


if __name__ == "__main__":
    evaluate()
