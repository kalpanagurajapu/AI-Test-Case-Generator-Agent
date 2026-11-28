
import json
import re

from langchain_ollama import ChatOllama
from prompts import SYSTEM_PROMPT, build_user_prompt


MODEL_NAME = "llama3.2:3b"


def get_ai_model():
    return ChatOllama(
        model=MODEL_NAME,
        temperature=0.2,
        format="json"
    )


def clean_json_response(response):
    if hasattr(response, "content"):
        response = response.content

    response = str(response).strip()

    response = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        response,
        flags=re.IGNORECASE
    )

    return json.loads(response)


def validate_test_cases(data):

    if not isinstance(data, dict):
        raise ValueError("AI response must be a JSON object.")

    required_top_fields = [
        "feature",
        "purpose",
        "assumptions",
        "test_cases"
    ]

    for field in required_top_fields:
        if field not in data:
            raise ValueError(f"Missing field: {field}")

    if not isinstance(data["assumptions"], list):
        raise ValueError("Assumptions must be a list.")

    if not isinstance(data["test_cases"], list):
        raise ValueError("Test cases must be a list.")

    if not data["test_cases"]:
        raise ValueError("AI did not generate any test cases.")

    required_case_fields = [
        "title",
        "scenario",
        "category",
        "preconditions",
        "test_steps",
        "test_data",
        "expected_result",
        "priority"
    ]

    valid_categories = ["Positive", "Negative", "Edge"]
    valid_priorities = ["High", "Medium", "Low"]

    text_fields = [
        "title",
        "scenario",
        "category",
        "preconditions",
        "expected_result"
    ]

    for index, case in enumerate(data["test_cases"], start=1):

        if not isinstance(case, dict):
            raise ValueError(f"Test case {index} is invalid.")

        # Handle missing priority
        if not case.get("priority"):
            case["priority"] = "Medium"
            data["assumptions"].append(
                f"Test case {index}: AI omitted priority. "
                "Defaulted to Medium; please review."
            )

        # Handle missing preconditions
        if (
            not isinstance(case.get("preconditions"), str)
            or not case["preconditions"].strip()
        ):
            case["preconditions"] = (
                "No specific preconditions provided. "
                "Tester should review."
            )

        # Handle missing test data
        if (
            not isinstance(case.get("test_data"), str)
            or not case["test_data"].strip()
        ):
            case["test_data"] = (
                "Not specified in requirement. "
                "Tester should define suitable test data."
            )

        # Check required fields
        for field in required_case_fields:
            if field not in case:
                raise ValueError(
                    f"Test case {index} missing {field}."
                )

        # Validate text fields
        for field in text_fields:
            if (
                not isinstance(case[field], str)
                or not case[field].strip()
            ):
                raise ValueError(
                    f"Test case {index}: {field} "
                    "must be non-empty text."
                )

        # Validate category
        if case["category"] not in valid_categories:
            raise ValueError(
                f"Test case {index} has invalid category."
            )

        # Validate priority
        if case["priority"] not in valid_priorities:
            raise ValueError(
                f"Test case {index} has invalid priority."
            )

        # Validate test steps
        if (
            not isinstance(case["test_steps"], list)
            or not case["test_steps"]
            or not all(
                isinstance(step, str) and step.strip()
                for step in case["test_steps"]
            )
        ):
            raise ValueError(
                f"Test case {index} must have valid test steps."
            )

    return data


def generate_test_cases(requirement, scenario_count=8):

    if not requirement or not requirement.strip():
        raise ValueError("Please enter a software requirement.")

    model = get_ai_model()

    messages = [
        ("system", SYSTEM_PROMPT),
        (
            "human",
            build_user_prompt(requirement, scenario_count)
        )
    ]

    response = model.invoke(messages)

    result = clean_json_response(response)

    return validate_test_cases(result)
