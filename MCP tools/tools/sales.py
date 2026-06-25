import pandas as pd
from db import get_connection


def get_sales_data():

    conn = get_connection("sales")

    query = """
    SELECT
        k.name,
        a.expected_value,
        a.actual_value,
        a.deviation_percent,
        a.severity,
        a.detected_at
    FROM Anomalies a
    JOIN KPI k
    ON a.kpi_id = k.id
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df.to_dict(orient="records")