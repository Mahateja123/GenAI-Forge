import mysql.connector
from database.db_config import DB_CONFIG

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

def get_policy_data(policy_number):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM policy WHERE policy_number = %s"
    cursor.execute(query, (policy_number,))
    result = cursor.fetchone()

    conn.close()
    return result


def get_claim_data(policy_number):
    """
    Return the most recent claim row for a given policy number.
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT *
        FROM claims
        WHERE policy_number = %s
        ORDER BY incident_date DESC
        LIMIT 1
    """
    cursor.execute(query, (policy_number,))
    result = cursor.fetchone()

    conn.close()
    return result