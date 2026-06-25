import pandas as pd
from db import get_connection


def get_delivery_performance():

    conn = get_connection("suppliers")

    query = """
    SELECT *
    FROM Supplier_Performance
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df.to_dict(orient="records")


def get_replenishment_history():

    conn = get_connection("suppliers")

    query = """
    SELECT *
    FROM Supplier_Performance
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return {
        "message": "Replenishment table not yet available",
        "supplier_summary": df.to_dict(orient="records")
    }