import pandas as pd
from db import get_connection


def get_promotion_performance():

    conn = get_connection("promotions")

    query = """
    SELECT *
    FROM Promotion_Performance
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df.to_dict(orient="records")