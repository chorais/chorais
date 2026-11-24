import { defineConfig } from 'vite';
import { sveltekit } from '@sveltejs/kit/vite';
import fs from 'fs';
import path from 'path';

// Standalone mode (`chorais presence`): the UI is served by the Vite dev/
// preview server while the backends run on separate origins. The browser
// fetches same-origin relative paths, so they must be proxied or they hit
// SvelteKit's HTML fallback (symptom: "Unexpected token '<', \"<!DOCTYPE\"...
// is not valid JSON" on login). Embedded mode (backend serves
// chorais/web/static) is unaffected: no Vite server is involved there.
//
// One backend origin (WS-1 / DEMO-AL:1, CAND-0146 D1 — single operator
// origin): the sutarti runtime now carries the governed security estate
// (auth/CSRF/session/rate-limit), so /auth/* is served by the SAME origin as
// /api/* and /ws/*. The former split (/auth → chorais web via
// VITE_WEB_ENDPOINT, default :8080) issued session cookies foreign to the
// sutarti session store — the split-brain behind the "logged in but every
// call 401s" and "connection rejected (403)" symptoms.
//   - /auth/*, /api/*, /ws/* → sutarti runtime (`VITE_API_ENDPOINT`, the
//     runner's --endpoint semantic: /auth/login, /api/execute, /api/observe,
//     /api/runtime/*, /api/live/*, /ws/live)
const sutartiEndpoint = process.env.VITE_API_ENDPOINT || 'http://localhost:8080';

const backendProxy = {
  '/auth': { target: sutartiEndpoint, changeOrigin: true },
  '/api': { target: sutartiEndpoint, changeOrigin: true },
  '/ws': { target: sutartiEndpoint, changeOrigin: true, ws: true }
};

export default defineConfig({
  plugins: [sveltekit()],
  server: {
    proxy: backendProxy
  },
  preview: {
    proxy: backendProxy
  },
  resolve: {
    alias: {
      $lib: path.resolve(__dirname, './src/lib'),
      $styles: path.resolve(__dirname, './src/styles')
    }
  },
  css: {
    preprocessorOptions: {
      scss: {
        additionalData: fs.readFileSync(path.resolve(__dirname, './src/styles/variables.scss'), 'utf-8') + '\n'
      }
    }
  }
});
