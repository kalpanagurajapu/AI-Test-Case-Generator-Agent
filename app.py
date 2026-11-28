
import streamlit as st
import pandas as pd

from agent import run_test_case_agent
from database import (
    initialize_database,
    save_test_cases,
    get_all_history,
    delete_history
)
from export_utils import convert_to_csv


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Test Case Generator Agent",
    page_icon="🧪",
    layout="wide"
)


# ---------------- DATABASE ----------------

initialize_database()


# ---------------- SESSION STATE ----------------

if "test_cases" not in st.session_state:
    st.session_state.test_cases = []

if "feature" not in st.session_state:
    st.session_state.feature = ""

if "purpose" not in st.session_state:
    st.session_state.purpose = ""

if "assumptions" not in st.session_state:
    st.session_state.assumptions = []

if "requirement" not in st.session_state:
    st.session_state.requirement = ""


# ---------------- CUSTOM STYLE ----------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.main-title {
    text-align: center;
    color: #243b64;
    font-size: 36px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 17px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">🧪 AI Test Case Generator Agent</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Convert software requirements into '
    'intelligent test cases using Local AI</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- SIDEBAR ----------------

st.sidebar.title("🧪 QA Testing Agent")

page = st.sidebar.radio(
    "Navigation",
    ["Generate Test Cases", "History", "About"]
)


# ---------------- DISPLAY FUNCTION ----------------

def display_test_cases(cases, key_prefix="case"):

    for index, case in enumerate(cases):

        with st.expander(
            f"TC-{index + 1:03d} | {case['title']}",
            expanded=False
        ):

            case["title"] = st.text_input(
                "Test Case Title",
                value=case["title"],
                key=f"{key_prefix}_title_{index}"
            )

            case["scenario"] = st.text_area(
                "Scenario",
                value=case["scenario"],
                key=f"{key_prefix}_scenario_{index}"
            )

            case["category"] = st.selectbox(
                "Category",
                ["Positive", "Negative", "Edge"],
                index=["Positive", "Negative", "Edge"].index(
                    case["category"]
                ),
                key=f"{key_prefix}_category_{index}"
            )

            case["preconditions"] = st.text_area(
                "Preconditions",
                value=case["preconditions"],
                key=f"{key_prefix}_preconditions_{index}"
            )

            steps_text = st.text_area(
                "Test Steps (one per line)",
                value="\n".join(case["test_steps"]),
                key=f"{key_prefix}_steps_{index}"
            )

            case["test_steps"] = [
                step.strip()
                for step in steps_text.splitlines()
                if step.strip()
            ]

            case["test_data"] = st.text_area(
                "Test Data",
                value=case["test_data"],
                key=f"{key_prefix}_data_{index}"
            )

            case["expected_result"] = st.text_area(
                "Expected Result",
                value=case["expected_result"],
                key=f"{key_prefix}_expected_{index}"
            )

            case["priority"] = st.selectbox(
                "Priority",
                ["High", "Medium", "Low"],
                index=["High", "Medium", "Low"].index(
                    case["priority"]
                ),
                key=f"{key_prefix}_priority_{index}"
            )


# ---------------- GENERATE PAGE ----------------

if page == "Generate Test Cases":

    st.header("📝 Enter Software Requirement")

    requirement = st.text_area(
        "Describe your software feature",
        placeholder=(
            "Example: A user should be able to register "
            "using name, email and password."
        ),
        height=150,
        key="requirement_input"
    )

    scenario_count = st.slider(
        "Number of test cases",
        min_value=3,
        max_value=15,
        value=8
    )

    if st.button(
        "🚀 Generate Test Cases",
        type="primary",
        use_container_width=True
    ):

        if not requirement.strip():
            st.warning("Please enter a software requirement.")

        else:
            try:
                with st.spinner(
                    "AI Agent is analyzing your requirement..."
                ):

                    result = run_test_case_agent(
                        requirement,
                        scenario_count
                    )

                    st.session_state.test_cases = (
                        result["test_cases"]
                    )

                    st.session_state.feature = (
                        result["feature"]
                    )

                    st.session_state.purpose = (
                        result["purpose"]
                    )

                    st.session_state.assumptions = (
                        result["assumptions"]
                    )

                    st.session_state.requirement = requirement

                st.success("Test cases generated successfully!")

            except Exception as error:
                st.error(
                    f"Generation failed: {error}"
                )

    if st.session_state.test_cases:

        st.divider()

        st.subheader("📊 Requirement Analysis")

        st.write(
            "**Feature:**",
            st.session_state.feature
        )

        st.write(
            "**Testing Purpose:**",
            st.session_state.purpose
        )

        if st.session_state.assumptions:
            st.warning("Assumptions made by AI")

            for assumption in st.session_state.assumptions:
                st.write(f"- {assumption}")

        st.divider()

        st.subheader("📋 Generated Test Cases")

        display_test_cases(
            st.session_state.test_cases
        )

        # Delete test cases
        if st.session_state.test_cases:

            delete_options = {
                f"TC-{i+1:03d} - {case['title']}": i
                for i, case in enumerate(
                    st.session_state.test_cases
                )
            }

            selected_delete = st.selectbox(
                "Select a test case to delete",
                ["None"] + list(delete_options.keys())
            )

            if st.button("🗑️ Delete Selected Test Case"):

                if selected_delete != "None":

                    index = delete_options[selected_delete]

                    st.session_state.test_cases.pop(index)

                    st.rerun()

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "💾 Save Test Cases",
                use_container_width=True
            ):

                try:
                    save_test_cases(
                        st.session_state.requirement,
                        {
                            "feature": st.session_state.feature,
                            "purpose": st.session_state.purpose,
                            "assumptions": st.session_state.assumptions,
                            "test_cases": st.session_state.test_cases
                        }
                    )

                    st.success("Test cases saved successfully!")

                except Exception as error:
                    st.error(f"Save failed: {error}")

        with col2:

            csv_data = convert_to_csv(
                st.session_state.test_cases
            )

            st.download_button(
                "📥 Download CSV",
                data=csv_data,
                file_name="generated_test_cases.csv",
                mime="text/csv",
                use_container_width=True
            )

        st.info(
            "Please review and verify AI-generated test cases "
            "before using them for actual software testing."
        )


# ---------------- HISTORY PAGE ----------------

elif page == "History":

    st.header("📚 Previous Test Case History")

    history = get_all_history()

    if not history:
        st.info("No saved test cases available yet.")

    else:

        for item in history:

            with st.expander(
                f"Record #{item['id']} | {item['feature']} | "
                f"{item['created_at']}"
            ):

                st.write("**Requirement:**", item["requirement"])

                st.write("**Purpose:**", item["purpose"])

                st.write("**Test Cases:**")

                history_df = pd.DataFrame(
                    item["test_cases"]
                )

                st.dataframe(
                    history_df,
                    use_container_width=True
                )

                history_csv = convert_to_csv(
                    item["test_cases"]
                )

                st.download_button(
                    "Download History CSV",
                    data=history_csv,
                    file_name=f"history_{item['id']}.csv",
                    mime="text/csv",
                    key=f"history_download_{item['id']}"
                )

                if st.button(
                    f"Delete History #{item['id']}",
                    key=f"delete_history_{item['id']}"
                ):

                    delete_history(item["id"])

                    st.success("History deleted.")

                    st.rerun()


# ---------------- ABOUT PAGE ----------------

elif page == "About":

    st.header("ℹ️ About This Project")

    st.markdown("""
    ### AI Test Case Generator Agent

    This application converts plain-language software
    requirements into structured manual test cases.

    **Technology Stack:**

    - Python
    - Streamlit
    - Ollama
    - Llama 3.2:3B
    - LangChain
    - SQLite
    - Pandas

    **Main Features:**

    - Requirement analysis
    - Positive, negative and edge scenarios
    - Test case generation
    - Priority assignment
    - Edit and delete
    - SQLite history
    - CSV export

    **Developed for:** XpertChamps AI Engineering Internship
    """)
