import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vite';
import ClosePlugin from './vite-close'

export default defineConfig({
  plugins: [sveltekit(), ClosePlugin()],
  server: {
    proxy: {
      '/api': {
        target: process.env.PUBLIC_API_BASE_URL || 'http://127.0.0.1:8000',
        changeOrigin: true,
        secure: false,
      }
    }
  }
});


