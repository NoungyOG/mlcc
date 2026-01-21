// composables/useApi.ts
export const useApi = () => {
  const config = useRuntimeConfig()

  // ✅ ใช้ชื่อเดียวกับ useAuth.ts (คุณใช้ 'token')
  const token = useCookie<string | null>('token', {
    sameSite: 'lax'
    // secure: process.env.NODE_ENV === 'production'
  })

  const request = async <T>(path: string, opts: any = {}) => {
    // ✅ ปล่อยให้ $fetch จัดการ baseURL + path เอง (ชัวร์สุด)
    return await $fetch<T>(path, {
      baseURL: config.public.apiBase, // เช่น http://127.0.0.1:5000/api
      ...opts,
      headers: {
        ...(opts.headers || {}),
        ...(token.value ? { Authorization: `Bearer ${token.value}` } : {})
      }
    })
  }

  return { request, token }
}
