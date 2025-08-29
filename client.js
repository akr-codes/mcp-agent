// client.js
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";

async function main() {
  // 1. Create stdio transport (spawns mongodb-mcp-server automatically)
  const transport = new StdioClientTransport({
    command: "npx",
    args: ["-y", "mongodb-mcp-server@latest"],
  });

  // 2. Create MCP client
  const client = new Client({
    name: "mcp-stdio-agent",
    version: "1.0.0",
  });

  // 3. Connect client <-> transport
  await client.connect(transport);
  console.log("✅ Connected to mongodb-mcp-server via stdio\n");

  // 4. Fetch and list tools
  const toolsResponse = await client.listTools();
  console.log("Available tools:");
  for (const tool of toolsResponse.tools ?? []) {
    console.log(`- ${tool.name}: ${tool.description || "<no description>"}`);
  }

  // 5. Close transport instead of client.disconnect()
  await transport.close();
  console.log("\n🔒 Transport closed, client shut down.");
}

main().catch((err) => {
  console.error("❌ Error in MCP stdio client:", err);
  process.exit(1);
});
