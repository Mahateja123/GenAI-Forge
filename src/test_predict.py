from predict import predict_fraud

sample_input = {
    "months_as_customer": 12,
    "age": 25,
    "policy_state": "OH",
    "policy_csl": "250/500",
    "policy_deductable": 1000,
    "policy_annual_premium": 1200.50,
    "umbrella_limit": 0,
    "insured_zip": 45202,
    "insured_sex": "MALE",
    "insured_education_level": "Bachelor",
    "insured_occupation": "Craft-repair",
    "insured_hobbies": "Chess",
    "insured_relationship": "Own-child",
    "capital-gains": 0,
    "capital-loss": 0,
    "incident_type": "Multi-vehicle Collision",
    "collision_type": "Rear Collision",
    "incident_severity": "Major Damage",
    "authorities_contacted": "Police",
    "incident_state": "OH",
    "incident_city": "Columbus",
    "incident_location": "Highway",
    "incident_hour_of_the_day": 23,
    "number_of_vehicles_involved": 3,
    "property_damage": "YES",
    "bodily_injuries": 2,
    "witnesses": 0,
    "police_report_available": "YES",
    "total_claim_amount": 95000,
    "injury_claim": 45000,
    "property_claim": 20000,
    "vehicle_claim": 30000,
    "auto_make": "BMW",
    "auto_model": "X5",
    "auto_year": 2022
}

prediction, probability = predict_fraud(sample_input)

print("Prediction:", prediction)
print("Probability:", probability)