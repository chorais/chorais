# Multi-stage build for Presence (SvelteKit frontend)
# Produces static artifacts for backend to serve
# Build from: docker/presence/

FROM node:20-alpine as builder

LABEL maintainer="Chorais Team"
LABEL description="Presence Frontend Build (SvelteKit)"

WORKDIR /app

# Copy package files
COPY presence/package*.json ./

# Install dependencies
RUN npm ci --only=production && \
    npm ci --only=dev

# Copy source code
COPY presence/ .

# Build SvelteKit project
RUN npm run build

# Production stage - minimal image
FROM node:20-alpine as production

WORKDIR /app

# Copy only build artifacts and runtime files
COPY --from=builder /app/build ./build
COPY --from=builder /app/node_modules ./node_modules
COPY presence/package*.json ./

# Expose port for node adapter
EXPOSE 3000

ENV NODE_ENV=production
ENV BODY_SIZE_LIMIT=0

# Serve built app
CMD ["node", "build"]

# Development stage - full source
FROM node:20-alpine as development

WORKDIR /app

# Copy everything
COPY presence/ .

# Install dependencies (dev too)
RUN npm ci

EXPOSE 5173

ENV NODE_ENV=development

# Watch for changes
CMD ["npm", "run", "dev", "--", "--host"]

# Output stage - extract build artifacts only
FROM scratch as artifacts

COPY --from=builder /app/build /build
