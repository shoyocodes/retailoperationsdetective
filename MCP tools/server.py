from fastmcp import FastMCP

from tools.inventory import get_inventory_levels
from tools.sales import get_sales_data
from tools.returns import (
    get_return_reasons,
    get_product_listing_changes,
)
from tools.customers import get_customer_complaints
from tools.promotions import get_promotion_performance
from tools.suppliers import (
    get_delivery_performance,
    get_replenishment_history,
)
from tools.knowledge import knowledge_search

mcp = FastMCP("Retail Operations Detective")

mcp.tool()(get_sales_data)
mcp.tool()(get_inventory_levels)
mcp.tool()(get_replenishment_history)
mcp.tool()(get_return_reasons)
mcp.tool()(get_product_listing_changes)
mcp.tool()(get_customer_complaints)
mcp.tool()(get_promotion_performance)
mcp.tool()(get_delivery_performance)
mcp.tool()(knowledge_search)

if __name__ == "__main__":
    mcp.run()