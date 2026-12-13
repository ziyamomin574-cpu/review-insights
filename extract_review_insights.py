import csv
import re
from pathlib import Path

import pandas as pd


SOURCE_DIR = Path(
    r"C:\Users\ziya samir momin\Downloads\review-insights-extraction-datasets\review-insights-extraction"
)
LABELED_PATH = SOURCE_DIR / "reviews_labeled.csv"
INPUT_PATH = SOURCE_DIR / "reviews_to_extract.csv"
OUTPUT_PATH = SOURCE_DIR / "reviews_extracted.csv"
PROJECT_OUTPUT_PATH = Path(__file__).resolve().with_name("reviews_extracted.csv")


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", str(text).lower()).strip()


def issue_type(text: str) -> str:
    value = normalize(text)

    damaged = [
        "chipped", "cracked", "gouge", "scratch", "scratched",
        "crushed", "dented", "damaged", "packed really well",
    ]
    missing = [
        "missing", "never in there", "got everything except", "only three",
        "only 3", "four legs", "no screws",
    ]
    assembly = [
        "two people", "two of us", "patience", "drill", "holes",
        "four hours", "only pictures", "hardware store",
        "washers were never", "washers were not",
    ]
    defect = [
        "broke", "broken", "flickering", "pilling", "peeling",
        "sheds", "shedding", "sinks", "wobble", "defect",
    ]
    misdescribed = [
        "smaller", "barely covers", "not the navy", "particle board",
        "polyester", "dry clean", "machine washable", "dimensions",
        "listing says", "product page",
    ]

    if any(phrase in value for phrase in damaged):
        return "damaged_in_shipping"
    if any(phrase in value for phrase in missing):
        return "missing_parts"
    if any(phrase in value for phrase in assembly):
        return "hard_to_assemble"
    if any(phrase in value for phrase in defect):
        return "quality_defect"
    if any(phrase in value for phrase in misdescribed):
        return "not_as_described"
    return "none"


def recommend(text: str) -> str:
    value = normalize(text)

    positive = [
        "would definitely buy again", "buy again", "already ordered",
        "worth every penny", "go for it", "recommend", "highly",
        "wouldn't hesitate", "would not hesitate", "give it a try",
    ]
    negative = [
        "would never order", "do not buy", "don't buy", "save your money",
        "wish i had", "not recommend", "wouldn't recommend",
        "would not recommend", "going back", "looking elsewhere",
    ]

    if any(phrase in value for phrase in positive):
        return "yes"
    if any(phrase in value for phrase in negative):
        return "no"
    return "not_stated"


def mentions_service(text: str) -> str:
    value = normalize(text)
    indicators = [
        "customer service", "support", "chat agent", "support line",
        "replacement", "refund", "return", "customer-service",
    ]
    return "yes" if any(phrase in value for phrase in indicators) else "no"


def main() -> None:
    unlabeled = pd.read_csv(INPUT_PATH)

    output = unlabeled.copy()
    output["issue_type"] = [
        issue_type(text) for text in unlabeled["review_text"]
    ]

    output["would_recommend"] = [
        recommend(text) for text in unlabeled["review_text"]
    ]
    output["mentions_customer_service"] = [
        mentions_service(text) for text in unlabeled["review_text"]
    ]

    output.to_csv(OUTPUT_PATH, index=False, quoting=csv.QUOTE_MINIMAL)
    output.to_csv(PROJECT_OUTPUT_PATH, index=False, quoting=csv.QUOTE_MINIMAL)
    print(f"Wrote {len(output)} rows to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
