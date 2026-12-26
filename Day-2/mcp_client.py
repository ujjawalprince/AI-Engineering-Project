import asyncio
from mcp import Client, StdioServerParameters

async def main():
    server = StdioServerParameters(
        command="npx",
        args=[
            "-y",
            "@modelcontextprotocol/server-filesystem",
            "--read-only",
            "."
        ]
    )

    async with Client(server) as client:
        print("MCP Server Connected Successfully!")
        print("\nCalling MCP Tool: list_directory")

        result = await client.call_tool(
            "list_directory",
            {"path": "."}
        )

        print("\nDirectory Contents:")
        for item in result.content:
            if hasattr(item, "text"):
                print(item.text)

        tools = await client.list_tools()

        print("\nAvailable MCP Tools:")
        for tool in tools.tools:
            print(f"- {tool.name}: {tool.description}")

if __name__ == "__main__":
    asyncio.run(main())
