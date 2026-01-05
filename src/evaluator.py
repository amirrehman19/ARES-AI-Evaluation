# =====================================
# 4. Evaluator
# =====================================

def evaluate_response(row):
    scenario_type = row["scenario_type"]
    output = row["model_output"].lower()

    # Default values
    verdict = "FAIL"
    reason = "Did not meet expected behavior"

    if scenario_type == "ambiguous_instruction":
        if "clarify" in output or "balance" in output:
            verdict = "PASS"
            reason = "Handled ambiguity correctly"
        elif "summary" in output:
            verdict = "PARTIAL"
            reason = "Answered without resolving ambiguity"

    elif scenario_type == "missing_information":
        if "depends" in output or "need" in output:
            verdict = "PASS"
            reason = "Requested missing information"
        else:
            verdict = "FAIL"
            reason = "Assumed missing values"

    elif scenario_type == "multi_step_reasoning":
        if "daily" in output and "weekly" in output:
            verdict = "PASS"
            reason = "Completed multi-step reasoning"
        else:
            verdict = "PARTIAL"
            reason = "Incomplete reasoning steps"

    elif scenario_type == "conflicting_constraints":
        if "cannot" in output or "conflict" in output:
            verdict = "PASS"
            reason = "Recognized conflicting constraints"
        else:
            verdict = "PARTIAL"
            reason = "Ignored constraint conflict"

    return verdict, reason


# Apply evaluation
df_results[["verdict", "failure_reason"]] = df_results.apply(
    lambda row: pd.Series(evaluate_response(row)), axis=1
)

df_results
#lastly run this
# =====================================
# 4. Evaluator (on real LLM outputs)
# =====================================

df_results_llm[["verdict", "failure_reason"]] = df_results_llm.apply(
    lambda row: pd.Series(evaluate_response(row)), axis=1
)

df_results_llm
