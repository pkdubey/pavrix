# REST API Reference (OpenAI-Compatible)

Served locally by `pavrix.server` (`PavRequestHandler` / `create_server()`) and `crates/pav-server`.

## Endpoints

- `GET /health` — Engine health check
- `GET /v1/agents` — List all 8 domain agents
- `POST /v1/chat/completions` — Chat completions
- `POST /v1/completions` — Text completions
- `POST /v1/embeddings` — Local token embeddings
- `POST /v1/voice` — VoiceAgent endpoint
