from mcp import ClientSession
from mcp.client.sse import sse_client

async def runsample():
    async with sse_client(url="http://localhost:8000/sse") as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
        
            #list avaialble tools
            tools = await session.list_tools()
           
            for tool in tools.tools:
                print(f"- {tool.name}: {tool.description or 'No description'}")

            #call a tool
            rslt = await session.call_tool("add", arguments={"a":40, "b":50})
            print( "rslt is add of a and b", rslt.content[0].text )
            print("      #############1           ")

            #call another tool
            rslt = await session.call_tool("subtract", arguments={"a":50, "b":40})
            print( rslt )
            print("rslt is subtract of b from a", rslt.content[0].text)
            print("      #############2           ")

            #call the get_current_time tool
            rslt = await session.call_tool("get_current_time")
            print("rslt for get_current_time is", rslt.content[0].text)
            print("      #############3           ")

            resources = await session.list_resources()
            for resource in resources.resources:
                print(f"- {resource.name}: {resource.description or 'No description'}")

            print("      #############4           ")
            #call another resource
            rslt = await session.read_resource("resource://some_static_resource")
            print("rslt is static resource",  rslt)
            print("rslt only in content", rslt.contents[0].text)
            print("      #############5           ")

            #call a resource
            name = "venkatesh"
            uri_to_pass = f"greeting://{name}"
            rslt = await session.read_resource(uri_to_pass)
            print(f"rslt for  {uri_to_pass} is :", rslt.contents[0].text)
            print("      #############6           ")

            #prompts
            prompts = await session.list_prompts()
            for prompt in prompts.prompts:
                print(f"- {prompt.name}: {prompt.description or 'No description'}")
            print("      #############7           ")

            #get a prompt
            rslt_prompt = await session.get_prompt("review_code", arguments={"code": "print('Hello, World!')"})
            print("rslt for rslt_prompt  is " , rslt_prompt)
            print("rslt for rslt_prompt only in content is:", rslt_prompt.messages[0].content.text)

            print("      #############8           ")


if __name__ == "__main__":
    import asyncio
    asyncio.run(runsample())
 