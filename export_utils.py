
import pandas as pd


def convert_to_csv(test_cases):
    rows = []

    for index, case in enumerate(test_cases, start=1):
        rows.append({
            "Test Case ID": f"TC-{index:03d}",
            "Title": case.get("title", ""),
            "Scenario": case.get("scenario", ""),
            "Category": case.get("category", ""),
            "Preconditions": case.get("preconditions", ""),
            "Test Steps": " | ".join(
                case.get("test_steps", [])
            ),
            "Test Data": case.get("test_data", ""),
            "Expected Result": case.get("expected_result", ""),
            "Priority": case.get("priority", "")
        })

    df = pd.DataFrame(rows)

    return df.to_csv(index=False).encode("utf-8-sig")
