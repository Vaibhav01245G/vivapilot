export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        background: '#09090b', // Deep dark
        surface: '#18181b',    // Slightly lighter dark
        primary: '#6366f1',    // Indigo glow
        accent: '#a855f7',     // Purple glow
      },
      backgroundImage: {
        'gradient-radial': 'radial-gradient(var(--tw-gradient-stops))',
      }
    },
  },
  plugins: [],
}