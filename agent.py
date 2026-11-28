
from test_case_generator import generate_test_cases


def run_test_case_agent(requirement, scenario_count=8):
    """
    Runs the AI Test Case Generator Agent.
    """

    if not requirement or not requirement.strip():
        raise ValueError(
            "Please enter a valid software requirement."
        )

    result = generate_test_cases(
        requirement=requirement,
        scenario_count=scenario_count
    )

    return {
        "feature": result["feature"],
        "purpose": result["purpose"],
        "assumptions": result["assumptions"],
        "test_cases": result["test_cases"]
    }
