import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

export default defineConfig({
  plugins: [react()],
  // Served under muslim.finance/peace/
  base: "/peace/",
  build: {
    outDir: "dist",
    emptyOutDir: true,
  },
});
