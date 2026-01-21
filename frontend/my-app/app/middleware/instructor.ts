export default defineNuxtRouteMiddleware(async () => {
  const auth = useAuth()
  if (!auth.user.value) {
    auth.ready.value = false
    await auth.init()
  }
  const role = String(auth.user.value?.role || 'user')
  if (!auth.token.value) return navigateTo('/login?next=/instructor/courses')
  if (!['instructor','admin'].includes(role)) return navigateTo('/')
})
