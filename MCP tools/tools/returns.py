import pandas as pd
from db import get_connection


def get_return_reasons():

    conn = get_connection("returns")

    query = """
    SELECT
        return_reason,
        COUNT(*) AS total_returns
    FROM Returns
    GROUP BY return_reason
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df.to_dict(orient="records")


def get_product_listing_changes():

    conn = get_connection("returns")

    query = """
    SELECT *
    FROM Product_Listing_Changes
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df.to_dict(orient="records")