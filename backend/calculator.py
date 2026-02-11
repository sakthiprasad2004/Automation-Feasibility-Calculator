def calculate_feasibility(data):
    manual_effort = (data['manual_time'] * data['frequency']) / 60
    automation_savings = manual_effort - data['maintenance_effort']

    if automation_savings <= 0:
        roi = float('inf')
    else:
        roi = data['automation_effort'] / automation_savings

    risk_score = (data['complexity'] * 2) + (data['error_rate'] / 10)

    if roi <= 3 and risk_score < 7:
        recommendation = "Strongly Automate"
    elif roi <= 6:
        recommendation = "Consider Automation"
    else:
        recommendation = "Not Worth Automating"

    return {
        "manual_effort": round(manual_effort, 2),
        "roi": round(roi, 2),
        "risk_score": round(risk_score, 2),
        "recommendation": recommendation
    }
