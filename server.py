
from fastmcp import FastMCP

mcp = FastMCP("Store Assistance Server")

INVENTORY_DB = {
    "keyboard": {
        "name": "Mechanical Keyboard RGB",
        "price": 2590,
        "stock": 15
    },
    "mouse": {
        "name": "Wireless Mouse",
        "price": 1290,
        "stock": 8
    },
    "monitor": {
        "name": "4K IPS Monitor",
        "price": 9990,
        "stock": 3
    },
}

@mcp.tool()
def check_product_stock(product_key: str) -> dict:
    """
    ค้นหาข้อมูลราคาและจำนวนสต็อกสินค้าจากรหัสหมวดหมู่
    เช่น keyboard, mouse, monitor
    """
    key = product_key.lower().strip()

    if key in INVENTORY_DB:
        return {
            "status": "Found",
            "Product": INVENTORY_DB[key]
        }

    return {
        "status": "Not found",
        "Product": f"ไม่พบสินค้า {product_key} ในระบบ"
    }


if __name__ == "__main__":
    mcp.run()
