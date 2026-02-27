import streamlit as st
from db_utils import get_policy_data, get_claim_data
from predict import predict_fraud
from ai_explainer import generate_explanation

st.title("Insurance Claim Fraud Detection System")

policy_number = st.number_input("Enter Policy Number")

# --- Fetch policy + claim data and keep in session_state so it survives reruns ---
if "policy_data" not in st.session_state:
    st.session_state["policy_data"] = None
if "claim_data" not in st.session_state:
    st.session_state["claim_data"] = None

if st.button("Fetch Policy"):
    policy_data = get_policy_data(policy_number)
    claim_data = get_claim_data(policy_number)

    st.session_state["policy_data"] = policy_data
    st.session_state["claim_data"] = claim_data

    st.write("Policy Details:", policy_data)
    st.write("Claim Details:", claim_data)

policy_data = st.session_state.get("policy_data")
claim_data = st.session_state.get("claim_data")

st.subheader("Enter Incident Details")

# Ask user for all key incident / claim fields (pre-fill from DB when available)
col1, col2 = st.columns(2)
with col1:
    incident_type = st.text_input(
        "Incident Type",
        value=(claim_data["incident_type"] if claim_data else "Single Vehicle Collision"),
    )
    collision_type = st.text_input(
        "Collision Type",
        value=(claim_data["collision_type"] if claim_data else "Rear Collision"),
    )
    incident_severity = st.text_input(
        "Incident Severity",
        value=(claim_data["incident_severity"] if claim_data else "Minor Damage"),
    )
    authorities_contacted = st.text_input(
        "Authorities Contacted",
        value="Police",
    )
    incident_state = st.text_input("Incident State", value="OH")
    incident_city = st.text_input("Incident City", value="Columbus")
    incident_location = st.text_input("Incident Location", value="Highway")
with col2:
    default_claim_amount = claim_data["total_claim_amount"] if claim_data else 0.0
    default_incident_hour = (
        claim_data["incident_hour_of_the_day"] if claim_data else 0
    )
    claim_amount = st.number_input(
        "Total Claim Amount", value=float(default_claim_amount)
    )
    incident_hour = st.number_input(
        "Incident Hour", value=float(default_incident_hour)
    )
    num_vehicles = st.number_input(
        "Number of Vehicles Involved",
        value=int(claim_data["number_of_vehicles_involved"])
        if claim_data
        else 1,
        min_value=1,
    )
    property_damage = st.text_input(
        "Property Damage (YES/NO)",
        value=(claim_data["property_damage"] if claim_data else "NO"),
    )
    bodily_injuries = st.number_input(
        "Bodily Injuries",
        value=int(claim_data["bodily_injuries"]) if claim_data else 0,
        min_value=0,
    )
    witnesses = st.number_input(
        "Witnesses",
        value=int(claim_data["witnesses"]) if claim_data else 0,
        min_value=0,
    )
    police_report_available = st.text_input(
        "Police Report Available (YES/NO)",
        value=(claim_data["police_report_available"] if claim_data else "NO"),
    )
    injury_claim = st.number_input(
        "Injury Claim",
        value=float(claim_data["injury_claim"]) if claim_data else float(claim_amount)
        * 0.4,
    )
    property_claim = st.number_input(
        "Property Claim",
        value=float(claim_data["property_claim"])
        if claim_data
        else float(claim_amount) * 0.3,
    )
    vehicle_claim = st.number_input(
        "Vehicle Claim",
        value=float(claim_data["vehicle_claim"])
        if claim_data
        else float(claim_amount) * 0.3,
    )

if st.button("Check Fraud"):
    if not policy_data:
        st.error("Please fetch a valid policy first.")
    else:
        try:
            # Base features from policy table
            final_data = {
                "months_as_customer": policy_data["months_as_customer"],
                "age": policy_data["age"],
                "policy_number": policy_data["policy_number"],
                "policy_state": policy_data["policy_state"],
                "policy_csl": policy_data["policy_csl"],
                "policy_deductable": policy_data["policy_deductable"],
                "policy_annual_premium": policy_data["policy_annual_premium"],
                "umbrella_limit": policy_data["umbrella_limit"],
                "insured_zip": policy_data["insured_zip"],
                "insured_sex": policy_data["insured_sex"],
                "insured_education_level": policy_data["insured_education_level"],
                "insured_occupation": policy_data["insured_occupation"],
                "insured_hobbies": policy_data["insured_hobbies"],
                "insured_relationship": policy_data["insured_relationship"],
                "capital-gains": policy_data["capital_gains"],
                "capital-loss": policy_data["capital_loss"],
                "auto_make": policy_data["auto_make"],
                "auto_model": policy_data["auto_model"],
                "auto_year": policy_data["auto_year"],
            }

            # Claim-related features – now taken from the user inputs above
            final_data.update(
                {
                    "incident_date": "2015-01-01",
                    "incident_type": incident_type,
                    "collision_type": collision_type,
                    "incident_severity": incident_severity,
                    "incident_hour_of_the_day": int(incident_hour),
                    "number_of_vehicles_involved": int(num_vehicles),
                    "property_damage": property_damage,
                    "bodily_injuries": int(bodily_injuries),
                    "witnesses": int(witnesses),
                    "police_report_available": police_report_available,
                    "total_claim_amount": float(claim_amount),
                    "injury_claim": float(injury_claim),
                    "property_claim": float(property_claim),
                    "vehicle_claim": float(vehicle_claim),
                }
            )

            # Columns that exist in the CSV but not DB schema (taken from inputs)
            final_data.update(
                {
                    "authorities_contacted": authorities_contacted,
                    "incident_state": incident_state,
                    "incident_city": incident_city,
                    "incident_location": incident_location,
                }
            )

            prediction, probability = predict_fraud(final_data)

            explanation = generate_explanation(final_data, prediction, probability)

            st.write("Fraud Prediction:", prediction)
            st.write("Probability:", probability)
            st.write("AI Explanation:")
            st.write(explanation)
        except Exception as e:
            st.exception(e)