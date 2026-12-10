import { fileURLToPath, URL } from 'node:url';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';
import { defineConfig } from 'vitest/config';

export default defineConfig({
  plugins: [react(), tailwindcss()],
  resolve: {
    alias: { '@': fileURLToPath(new URL('./src', import.meta.url)) },
  },
  server: {
    host: '127.0.0.1',
    port: 5173,
    strictPort: true,
    ws: {
      path: '/__vite_hmr',
      clientPort: Number(process.env.REPAIRFLOW_HTTP_PORT ?? 8080),
    },
    fs: { strict: true, allow: [fileURLToPath(new URL('.', import.meta.url))] },
    watch: { usePolling: process.env.REPAIRFLOW_VITE_POLLING === '1' },
  },
  test: {
    environment: 'jsdom',
    setupFiles: ['./tests/setup.ts'],
    include: ['tests/**/*.test.ts', 'tests/**/*.test.tsx'],
  },
});
