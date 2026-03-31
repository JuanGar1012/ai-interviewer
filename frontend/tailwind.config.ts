import type { Config } from "tailwindcss";

export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#0F172A",
        mist: "#E2E8F0",
        canvas: "#F6F7FB",
        signal: "#0F766E",
        ember: "#EA580C",
        slate: "#334155",
        plum: "#7C3AED"
      },
      fontFamily: {
        sans: ["Space Grotesk", "IBM Plex Sans", "Segoe UI", "sans-serif"],
        display: ["Sora", "Space Grotesk", "Segoe UI", "sans-serif"]
      },
      boxShadow: {
        panel: "0 20px 60px rgba(15, 23, 42, 0.12)",
        soft: "0 10px 30px rgba(15, 23, 42, 0.08)"
      },
      backgroundImage: {
        halo: "radial-gradient(circle at top, rgba(14, 165, 233, 0.18), transparent 38%)",
        aurora: "linear-gradient(135deg, rgba(15,118,110,0.12), rgba(124,58,237,0.08), rgba(234,88,12,0.12))"
      }
    }
  },
  plugins: []
} satisfies Config;

