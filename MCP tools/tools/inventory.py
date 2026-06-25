import pandas as pd
from db import get_connection


def get_inventory_levels():

    conn = get_connection("inventory")

    query = """
    SELECT
        sku_id,
        sku_code,
        stock_quantity,
        reorder_lvl
    FROM SKU
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df.to_dict(orient="records")