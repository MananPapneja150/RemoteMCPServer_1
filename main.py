import random
from fastmcp import FastMCP

mcp = FastMCP(name = "DemoServer")

@mcp.tool
def roll_dice(n_dice: int = 1) -> list[int]:
    return [random.randint(1, 6) for _ in range(n_dice)]

@mcp.tool
def add_numbers(a: float,b: float) -> float:
    return a+b

@mcp.resource("resource://testing_resource",mime_type="application/json")
def get_resources():
    with open("resource.json","r",encoding="utf-8") as f:
        return f.read();

if __name__ == "__main__":
    # mcp.run()
    mcp.run(transport="http",host="0.0.0.0", port=8000)
