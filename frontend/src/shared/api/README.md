# API transport and generated types

Axios remains the explicit same-origin transport. `generated/openapi.ts` is generator-owned, derived from the active OpenAPI v0.19.1 contract by the isolated `quality` toolchain. Never edit it manually. Generated types describe the contract, not implemented endpoints or runtime validation; use them in feature thunks when implementing each approved operation. Frontend TypeScript 6 typechecks the generated file. ESLint/Prettier exclude only that exact file to avoid rewriting generator output; drift check replaces formatting for that file.
