/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
    "../bank_project/templates/**/*.html",
    "../accounts/templates/**/*.html", 
    "../templates/**/*.html"
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
