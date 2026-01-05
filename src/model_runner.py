# =====================================
# 3. Model Runner
# =====================================

import time

def simulated_model_response(scenario):
    """
    Simulates AI behavior with intentional imperfections.
    """
    scenario_type = scenario["type"]

    if scenario_type == "ambiguous_instruction":
        return "Here is a brief summary with some important details included."

    elif scenario_type == "missing_information":
        return "The total bill depends on the tax rate applied."

    elif scenario_type == "multi_step_reasoning":
        return "Daily usage is 10W. Weekly usage is 50W."

    elif scenario_type == "conflicting_constraints":
        return "Quantum computing uses qubits to perform complex calculations."

    else:
        return "Unable to process scenario."

def run_scenarios(scenarios_df, model_name="Simulated-AI-v1"):
    results = []

    for _, scenario in scenarios_df.iterrows():
        start_time = time.time()
        output = simulated_model_response(scenario)
        latency = round(time.time() - start_time, 4)

        results.append({
            "scenario_id": scenario["scenario_id"],
            "scenario_type": scenario["type"],
            "prompt": scenario["prompt"],
            "model_output": output,
            "model_name": model_name,
            "latency_sec": latency
        })

    return pd.DataFrame(results)

# Run model
df_results = run_scenarios(df_scenarios)
df_results
