export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        brand: {
          50:  "#f5f0ff",
          100: "#ede0ff",
          200: "#d8bfff",
          300: "#b88fff",
          400: "#9458f7",
          500: "#7a30e8",
          600: "#6318cc",
          700: "#4e0fa6",
          800: "#3d0e87",
          900: "#2d0c6b",
          950: "#1a0545",
        },
        sidebar: {
          DEFAULT: "#2D1B4E",
          dark:    "#1f1038",
          light:   "#3D2060",
        },
        accent: {
          DEFAULT: "#E5323B",
          hover:   "#c4242c",
          light:   "#fce8e9",
        },
        surface: {
          DEFAULT: "#F0EEF5",
          card:    "#ffffff",
        },
      },
    },
  },
  plugins: [],
};
