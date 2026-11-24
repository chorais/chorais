// Pure client-side SPA mode (required for adapter-static + fallback).
// Without this, the built app expects server-rendered data payloads
// that the static/embedded hosting never provides.
export const ssr = false;
