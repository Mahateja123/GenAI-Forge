CREATE DATABASE IF NOT EXISTS insurance_ai;
USE insurance_ai;

CREATE TABLE IF NOT EXISTS policy (
    policy_number INT PRIMARY KEY,
    months_as_customer INT,
    age INT,
    policy_state VARCHAR(10),
    policy_csl VARCHAR(20),
    policy_deductable FLOAT,
    policy_annual_premium FLOAT,
    umbrella_limit BIGINT,
    insured_zip INT,
    insured_sex VARCHAR(10),
    insured_education_level VARCHAR(50),
    insured_occupation VARCHAR(50),
    insured_hobbies VARCHAR(50),
    insured_relationship VARCHAR(50),
    capital_gains INT,
    capital_loss INT,
    auto_make VARCHAR(50),
    auto_model VARCHAR(50),
    auto_year INT
);

CREATE TABLE IF NOT EXISTS claims (
    claim_id INT AUTO_INCREMENT PRIMARY KEY,
    policy_number INT,
    incident_date DATE,
    incident_type VARCHAR(50),
    collision_type VARCHAR(50),
    incident_severity VARCHAR(50),
    incident_hour_of_the_day INT,
    number_of_vehicles_involved INT,
    property_damage VARCHAR(10),
    bodily_injuries INT,
    witnesses INT,
    police_report_available VARCHAR(10),
    total_claim_amount FLOAT,
    injury_claim FLOAT,
    property_claim FLOAT,
    vehicle_claim FLOAT,
    fraud_prediction VARCHAR(5),
    fraud_probability FLOAT,
    FOREIGN KEY (policy_number) REFERENCES policy(policy_number)
);