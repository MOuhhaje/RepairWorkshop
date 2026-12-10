ARG NODE_IMAGE=node:24.23.0-trixie-slim@sha256:83079001d4ca6bf276035aa1c7b819b9542fc87a858a4fdc52ccc014bbf92143
FROM $NODE_IMAGE
RUN npm install --global npm@11.21.3 && node --version && npm --version
WORKDIR /app
