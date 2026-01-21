export default defineNuxtRouteMiddleware((to) => {
  // ✅ อ่าน role จาก cookie (ใช้ได้ทั้ง SSR + client)
  const role = useCookie<string | null>('auth_role').value

  // ✅ ถ้าไม่ใช่ admin → เด้งไป admin login (ไม่ใช่ /login)
  if (role !== 'admin') {
    return navigateTo(`/admin/login?next=${encodeURIComponent(to.fullPath)}`)
  }
})
