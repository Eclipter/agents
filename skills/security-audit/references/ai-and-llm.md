# AI and LLM systems

## Control checks

- Treat retrieved documents, prompts, tool results, and agent messages as data from their recorded sources. Only trusted application policy assigns authority.
- Apply user and tenant access controls at retrieval and memory reads. Include source permissions, indexing, cache keys, and persistence when tracing where context comes from.
- Bind tool calls to the requesting principal. The tool boundary independently checks permissions, arguments, destinations, and any required approval against the action actually taken.
- Scope agent delegation and MCP tool access to the task. Check tool registration, credential scope, and whether delegated results can change permissions or invoke further actions.
- Apply output and logging controls to transcripts, citations, tool results, and streamed responses. Validate model output before it reaches an interpreter or privileged action.

## Source evidence

Read message construction, retrieval filters, memory stores, tool dispatchers, approval state, and response filters. Check existing assertions for permission decisions and action binding. Record unknown connector permissions and model or tool configuration separately.
