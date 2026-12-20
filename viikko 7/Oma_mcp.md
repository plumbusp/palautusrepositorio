## Did the agent know how to use your server's tools correctly?
Opencode agentti can use my server's tool correctly. 

## How did docstrings affect the agent's behavior?
I didnt use docsteing and I didnt notice any difference. Maybe my testing cases were too narrow and perhaps in more natural contest docsteing will help with MCP usage.

## What risks would be associated with a server that could also modify data, or that would retrieve data from untrusted sources?
Agent decides on its own which tools to call, so if it misreads my requests and to be requested to perform critical function tools that i have in my mcp server (e.g. delete, update ), consequences may be big. Also the web from which agenr fetches the data may try to corrupt agent with a prompt injection
