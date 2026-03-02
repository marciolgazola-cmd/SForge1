import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: ["class"],
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./lib/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        bg: {
          950: "#090c12",
          900: "#0f1420",
          800: "#161d2c",
        },
        panel: {
          900: "#111827",
          800: "#1b2434",
          700: "#243245",
        },
        accent: {
          400: "#5d9bff",
          500: "#3d7bfd",
          600: "#2e63d3",
        },
      },
      boxShadow: {
        soft: "0 10px 30px rgba(0, 0, 0, 0.25)",
      },
      borderRadius: {
        xl2: "1rem",
      },
      backgroundImage: {
        "hero-grid":
          "radial-gradient(circle at 20% 10%, rgba(61, 123, 253, 0.20), transparent 35%), radial-gradient(circle at 80% 20%, rgba(50, 180, 255, 0.14), transparent 35%), linear-gradient(145deg, #0b1020 0%, #0f1526 40%, #131c31 100%)",
      },
    },
  },
  plugins: [],
};

export default config;
