FROM python:3.12-slim-bookworm

RUN mkdir -p /usr/local/app/cache
WORKDIR /usr/local/app

COPY --from=docker.io/astral/uv:latest /uv /uvx /bin/

ENV TRANSFORMERS_CACHE=/usr/local/app/cache
ENV HF_HOME=/usr/local/app/cache
ENV HUGGINGFACE_HUB_CACHE=/usr/local/app/cache
ENV PYTHONUNBUFFERED=1

COPY pyproject.toml pyproject.toml
COPY src ./src

RUN uv sync

EXPOSE 6970

CMD ["uv", "run", "src/main.py"]
