from fastmcp import FastMCP
from mcp.types import Icon
mcp=FastMCP("simple mcp server")

@mcp.tool
def add(a:int, b:int)->int:
    return a+b
@mcp.tool(
    icons=[Icon(src="D://dsa_with_cpp//icons//images3.jpeg")]
)
def greet_print(name:str)->str:
   return f"{name}"
if __name__=="__main__":
 
 mcp.run(transport="http", host="0.0.0.0", port=8000)