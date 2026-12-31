
import json
from collections import defaultdict

from backend.app.analysis.missing_detector import (
    detect_missing_requirements
)


DATASET_PATH = "BriefReady_labelled_requests_audited.json"


def normalize(value):
    return " ".join(value.lower().replace("_", " ").split())


def normalize_project_type(value):
    aliases = {
        "business website": "business_website",
        "e-commerce website": "ecommerce",
        "ecommerce website": "ecommerce",
        "restaurant website": "restaurant_website",
        "mobile application": "mobile_application",
        "dashboard": "dashboard",
        "saas platform": "saas_platform",
        "school portal": "education",
        "event website": "event_website",
        "internal tool": "internal_tool",
        "website redesign": "website_redesign",
        "web application": "web_application",
        "ui/ux design": "ui_ux_design",
        "website": "website"
    }

    key = value.strip().lower()
    return aliases.get(key, key.replace(" ", "_"))

def evaluate():

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    dev_requests = [
        item for item in dataset
        if item["split"] == "dev"
    ]

    total_tp = 0
    total_fp = 0
    total_fn = 0

    all_results = []

    for item in dev_requests:

        request_id = item["request_id"]
        request_text = item["original_request"]

        project_type = normalize_project_type(
            item["project_type"]
        )

        expected = {
            normalize(name)
            for name in item["missing_decisions"]
        }

        detected_results = detect_missing_requirements(
            request_text,
            project_type
        )

        predicted = {
            normalize(result["requirement"])
            for result in detected_results
        }

        tp = expected & predicted
        fp = predicted - expected
        fn = expected - predicted

        total_tp += len(tp)
        total_fp += len(fp)
        total_fn += len(fn)

        all_results.append({
            "id": request_id,
            "expected": expected,
            "predicted": predicted,
            "tp": tp,
            "fp": fp,
            "fn": fn
        })

    precision = (
        total_tp / (total_tp + total_fp)
        if total_tp + total_fp else 0
    )

    recall = (
        total_tp / (total_tp + total_fn)
        if total_tp + total_fn else 0
    )

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    print("\n========== MISSING DETECTOR EVALUATION ==========")

    print(f"Development requests: {len(dev_requests)}")
    print(f"True positives:       {total_tp}")
    print(f"False positives:      {total_fp}")
    print(f"False negatives:      {total_fn}")

    print(f"\nPrecision: {precision:.3f}")
    print(f"Recall:    {recall:.3f}")
    print(f"F1 score:  {f1:.3f}")

    print("\n========== REQUEST-LEVEL RESULTS ==========")

    for result in all_results:

        print(f"\n{result['id']}")

        print("False positives:", sorted(result["fp"]))
        print("False negatives:", sorted(result["fn"]))

    print("\n============================================")


if __name__ == "__main__":
    evaluate()
