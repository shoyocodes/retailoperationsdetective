import pandas as pd
from db import get_connection


def get_customer_complaints():

    conn = get_connection("customers")

    query = """
    SELECT
        customer_id,
        query_type,
        subject,
        priority,
        status,
        created_at
    FROM Customer_Queries
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df.to_dict(orient="records")