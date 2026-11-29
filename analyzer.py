# This file is deprecated - analysis functionality moved to npa_logic.py
# Keeping for backward compatibility but not used in the new NPA+ system

def calculate_npi(electricity, fuel, water, plastic):
    # Legacy function - kept for compatibility
    # New comprehensive analysis is in npa_logic.py
    score = (
        electricity * 0.4 +
        fuel * 0.3 +
        water * 0.2 +
        plastic * 0.1
    )

    if score < 50:
        level = "Low Impact"
    elif score < 100:
        level = "Medium Impact"
    else:
        level = "High Impact"

    return score, level