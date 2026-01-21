export default defineNuxtConfig({
  modules: ['@nuxt/eslint', '@nuxt/ui'],
  devtools: { enabled: true },
  css: ['~/assets/css/main.css'],
  compatibilityDate: '2025-01-15',

  runtimeConfig: {
  public: {
    apiBase: 'http://localhost:5000/api'
  }
}
})
