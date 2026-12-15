from google.cloud import bigquery

client = bigquery.Client()

def get_stale_profiles():

    query = """
    SELECT
        employee_id,
        employee_name,
        email_tracker,
        days_since_update
    FROM
        `geglobal-level-program.whoz_monitoring.v_stale_profiles`
    """

    rows = client.query(query).result()

    return [dict(row) for row in rows]