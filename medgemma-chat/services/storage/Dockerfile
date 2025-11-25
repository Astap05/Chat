FROM python:3.12-slim-bookworm
WORKDIR /usr/local/app

COPY --from=docker.io/astral/uv:latest /uv /uvx /bin/
COPY pyproject.toml pyproject.toml
COPY src ./src

EXPOSE 8080

CMD ["uv", "run", "src/main.py"]
