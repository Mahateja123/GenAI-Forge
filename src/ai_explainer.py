def generate_explanation(data, prediction, probability):
    """
    Simple rule-based explanation that does not call external APIs.
    This keeps the project self-contained and avoids OpenAI version issues.
    """
    risk_text = (
        "likely NOT fraudulent"
        if str(prediction).upper() in ["N", "NO", "0"]
        else "LIKELY FRAUDULENT"
    )

    reasons = []
    amount = float(data.get("total_claim_amount", 0) or 0)
    months = int(data.get("months_as_customer", 0) or 0)
    hour = int(data.get("incident_hour_of_the_day", 0) or 0)

    if amount > 50000:
        reasons.append("very high total claim amount compared to typical cases")
    if months < 12:
        reasons.append("customer has been with the company for a short time")
    if hour < 5 or hour > 22:
        reasons.append("incident occurred at an unusual time of day")

    if not reasons:
        reasons.append(
            "claim characteristics are similar to many previous non-fraudulent claims"
        )

    explanation = (
        f"Based on the model, this claim is {risk_text} "
        f"with an estimated probability of {probability:.2f}.\n\n"
        f"Key factors considered:\n"
        f"- Claim amount: {amount}\n"
        f"- Months as customer: {months}\n"
        f"- Incident hour of the day: {hour}\n\n"
        f"Why the model might think this way:\n"
        f"- " + "\n- ".join(reasons)
    )

    return explanation

