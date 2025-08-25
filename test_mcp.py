import asyncio
import json
import subprocess
import os

async def run_zoom_mcp():
    env = os.environ.copy()
    env["ZOOM_ACCOUNT_ID"] = "identifier"
    env["ZOOM_CLIENT_ID"] = "identity"
    env["ZOOM_CLIENT_SECRET"] = "s"

    proc = await asyncio.create_subprocess_exec(
        "node", "zoom-mcp-server/dist/index.js",
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=env
    )

    async def send(msg):
        proc.stdin.write((json.dumps(msg) + "\n").encode())
        await proc.stdin.drain()
        resp = await proc.stdout.readline()
        print("Response:", resp.decode())
        return json.loads(resp.decode())

    # Step 1: Initialize
    await send({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-02-01",
            "capabilities": {},
            "clientInfo": {"name": "python-mcp-client", "version": "0.1.0"}
        }
    })

    # Step 2: Ask for tool list
    tools = await send({
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/list",
        "params": {}
    })
    print("Available tools:", tools)

    # Step 3: Call a valid tool (e.g. get_meetings)
    tool_msg = {
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {
            "name": "get_meetings",
            "arguments": {}  # no args required
        }
    }
    await send(tool_msg)

asyncio.run(run_zoom_mcp())
