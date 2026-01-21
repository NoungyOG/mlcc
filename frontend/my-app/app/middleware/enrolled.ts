export default defineNuxtRouteMiddleware(async (to) => {
  const { request } = useApi()
  const id = String(to.params.id)
  const res: any = await request(`/my-courses/${id}/access`, { method: 'GET' })
  if (!res?.allowed) return navigateTo('/my-courses')
})
