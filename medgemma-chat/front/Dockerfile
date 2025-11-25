FROM oven/bun:latest AS builder
WORKDIR /app
COPY . .
RUN bun install && bun run vite build

FROM oven/bun:latest
WORKDIR /app
COPY --from=builder /app/build ./build
COPY --from=builder /app/package.json ./
RUN bun install --production
CMD ["bun", "run", "build/index.js"]
