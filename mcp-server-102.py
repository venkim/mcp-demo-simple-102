from datetime import datetime, timezone

from mcp.server  import MCPServer

mcp = MCPServer("demo-102")

@mcp.tool()
def add(a: int,  b: int) -> int:
    "Add two numbers"
    print(f"Adding {a} and {b}")
    return a + b

@mcp.tool()
def subtract(a: int, b:int) -> int:
    "subtract b from a"
    print(f"Subtracting {b} from {a}")
    return a - b

@mcp.tool()
def get_current_time() -> str:
    "Return the current time in UTC"
    return datetime.now(timezone.utc).isoformat()

@mcp.resource("greeting://{name}")
def greet(name: str) -> str:
    "Greet the user"
    print(f"Greeting {name}")
    return f"Hello, {name}!"

@mcp.resource("resource://some_static_resource")
def get_static_resource() -> str:
    "Get a static resource"
    print("Fetching static resource")
    return "This is a static resource"

@mcp.prompt()
def review_code(code: str) -> str:
    "Review the provided code"
    print(f"Reviewing code: {code}")
    return f"Here is a review of the code: {code}"


@mcp.prompt()
def debug_error(error: str) -> str:
    "Debug an error"
    return [
        {"user" :"I'm seeing this error:"},
        {"user": "{error}"},
        {"assistant": "I see the error you mentioned. I will help you debug it. What have you tried so far?"}        
    ]


if __name__ == "__main__":
    mcp.run(transport='sse')