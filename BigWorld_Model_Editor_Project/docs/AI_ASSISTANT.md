# BigWorld AI Assistant

The assistant is limited to BigWorld/Core model and resource research for World of Tanks. It is not a general game-client or gameplay-code assistant.

## Main GUI controls

- **Start AI** starts the assistant and opens its separate window.
- **Stop AI** stops accepting new requests and discards results from requests that are still running. An HTTP request already in progress may finish in its background thread (provider timeout: 90 seconds). It does not stop the editor, resource workers or the separately running Ollama service.
- **Local** allows requests only to the local Ollama service.
- **Local + Internet** enables both Local and Internet providers. Select the provider for each message in the assistant window.

The assistant retrieves relevant readable source, documentation and knowledge files from this project for each question, including text extracted from DOCX research documents. If a supported model resource is currently open in the editor, the matching read-only worker analyzes it and the assistant receives the structured analysis result. Raw binary bytes are not sent. The assistant does not execute project code, and it never writes or deletes project files.

## Local provider (recommended)

Install Ollama separately from the editor and start its local service. Then download a model, for example:

```bat
ollama pull qwen2.5-coder:7b
```

The default endpoint is `http://127.0.0.1:11434`. The default model is `qwen2.5-coder:7b`.

Optional Windows environment variables:

- `BWME_OLLAMA_URL` — alternate Ollama endpoint.
- `BWME_OLLAMA_MODEL` — model name installed in Ollama.

Example:

```bat
setx BWME_OLLAMA_MODEL "qwen2.5-coder:7b"
```

Restart the editor after changing environment variables.

## Internet provider

The Internet provider uses an OpenAI-compatible Chat Completions endpoint. It is available only when the main GUI mode is **Local + Internet**. This first implementation connects to a cloud AI model; it does not perform live web searches or browse arbitrary websites.

Set the API key outside the project, as a Windows environment variable:

```bat
setx OPENAI_API_KEY "your-api-key"
```

Optional variables:

- `BWME_OPENAI_MODEL` — defaults to `gpt-4.1-mini`.
- `BWME_OPENAI_BASE_URL` — defaults to `https://api.openai.com/v1/chat/completions`.

Restart the editor after setting the key. The key is not stored in the repository or in the assistant's conversation history.

When **Internet** is selected for a message, the current question, retrieved readable project context and any structured active-resource worker analysis are sent to the configured provider. Previous chat turns are not included in Internet requests; chat history is kept for Local requests only. Do not select Internet for confidential project material. Raw binary resource contents are never included automatically.

## Scope and evidence rules

The system prompt restricts the assistant to:

- `.model`, `.visual_processed`, `.primitives_processed`;
- PackedSection and BinSection structures;
- XML, OBJ, DDS, MFM/materials, geometry, textures, LOD and resource dependencies.

The assistant must distinguish:

- **CONFIRMED** — directly supported by project evidence or a reproducible test;
- **HYPOTHESIS** — a plausible interpretation that still needs validation;
- **UNKNOWN** — the structure or meaning is not established.

Unknown binary values must not be guessed or silently rewritten. The editor remains Python 2.7 compatible; code suggestions for editor modules must use Python 2.7 syntax.
