import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
export default defineConfig({ base: '/cgi/ThirdParty/left-fnui/index.cgi/', plugins: [react()], build: { outDir: 'demo-dist' } });
