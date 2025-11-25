![preview](https://codeberg.org/bbb/medgemma-chat/src/branch/master/assets/screenshot.png)
# Medgemma chat
Simple web chat with medgemma llm
 - Backend created with [FastApi](https://fastapi.tiangolo.com/)
 - Frontend created with [Svelte](https://svelte.dev/)

## Features
 - Microservice backend architecture
 - REST api
 - hire me pls =)

## Project file structure
```
├── front         frontend app
└── services
    ├── gateway   main service
    ├── medgemma  llm service
    └── storage   context/message history storage service
```

## How to run
1. [Native](#native-run)
2. [Docker](#docker-run)

## Native run
### Dependencies
 - [uv](https://docs.astral.sh/uv/)
 - [bun](https://bun.com/)
### Prerequisites
 1. Configure .env for frontend (see ./front/.env.example for details)
 2. Configure .env for storage (see ./services/storage/.env.example for details)
 3. Configure .env for medgemma (see ./services/medgemma/.env.example for details). **Dont forget to paste your valid [Huggingface acess token](https://huggingface.co/settings/tokens)**
 4. Configure .env for gateway (see ./services/gateway/.env.example for details)
 5. Run each service
```bash
# run storage service
cd services/storage
uv run src/main.py

# run medgemma service
cd services/medgemma
uv run src/main.py

# run gateway service
cd services/gateway
uv run src/main.py

# run frontend
cd front
bun run build
cd build
bun run index.js
```
 6. Paste frontend app address in your favorive browser. Done!
#### Important!
 - Make sure the service addresses entered in ```.env```'s are identical, otherwise nothing will work.
## Docker run
### Dependencies
 - docker-compose
### Prerequisites
 1. set [HUGGING_FACE_TOKEN](https://huggingface.co/settings/tokens) env var
 2. docker-compose up --build
