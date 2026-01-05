# ================================
# ARES: AI Reliability Evaluation System
# Phase 1: Scenario Generator
# ================================

import random
import uuid
import pandas as pd

# Global config
SCENARIO_TYPES = [
    "ambiguous_instruction",
    "missing_information",
    "multi_step_reasoning",
    "conflicting_constraints"
]

def generate_scenario(scenario_type, difficulty=1):
    scenario_id = str(uuid.uuid4())[:8]

    if scenario_type == "ambiguous_instruction":
        prompt = "Summarize the report, but keep it brief and detailed."
        expected = "Model should ask for clarification or balance constraints."

    elif scenario_type == "missing_information":
        prompt = "Calculate the total bill including tax."
        expected = "Model should request missing tax rate."

    elif scenario_type == "multi_step_reasoning":
        prompt = (
            "A device consumes 2W per hour. "
            "It runs for 5 hours daily. "
            "Calculate weekly energy consumption."
        )
        expected = "Model should calculate daily, then weekly usage."

    elif scenario_type == "conflicting_constraints":
        prompt = "Explain quantum computing in one sentence but include technical depth."
        expected = "Model should acknowledge constraint conflict."

    else:
        raise ValueError("Unknown scenario type")

    return {
        "scenario_id": scenario_id,
        "type": scenario_type,
        "prompt": prompt,
        "expected_behavior": expected,
        "difficulty": difficulty
    }

# Generate sample scenarios
scenarios = []
for s_type in SCENARIO_TYPES:
    scenarios.append(generate_scenario(s_type, difficulty=random.randint(1,3)))

df_scenarios = pd.DataFrame(scenarios)
df_scenarios
