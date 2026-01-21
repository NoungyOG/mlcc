// composables/useAuth.ts
import { computed } from 'vue'

type AuthUser = {
  id?: string
  name?: string
  email?: string
  avatarUrl?: string
  role?: 'user' | 'instructor' | 'admin' | string // ✅ เพิ่ม
}

type LoginResponse = {
  access_token: string
  token_type?: string
  user?: AuthUser
}

const API_BASE = 'http://127.0.0.1:8000/auth'

export const useAuth = () => {
  const token = useCookie<string | null>('token', {
    sameSite: 'lax',
    secure: process.env.NODE_ENV === 'production',
  })

  const user = useState<AuthUser | null>('auth_user', () => null)
  const ready = useState<boolean>('auth_ready', () => false)
  const loading = useState<boolean>('auth_loading', () => false)
  const lastError = useState<any>('auth_last_error', () => null)

  const isLoggedIn = computed(() => !!user.value)
  const role = computed(() => String(user.value?.role || 'user'))
  const isInstructor = computed(() => ['instructor', 'admin'].includes(role.value))
  const isAdmin = computed(() => role.value === 'admin')

  const setSession = (newToken: string, newUser?: AuthUser | null) => {
    token.value = newToken
    if (newUser !== undefined) user.value = newUser
    ready.value = true
  }

  const clearSession = () => {
    token.value = null
    user.value = null
  }

  const init = async () => {
    if (ready.value || loading.value) return
    loading.value = true
    lastError.value = null

    try {
      if (!token.value) {
        user.value = null
        return
      }

      const me = await $fetch<AuthUser>(`${API_BASE}/me`, {
        headers: { Authorization: `Bearer ${token.value}` },
      })

      user.value = me
    } catch (e) {
      clearSession()
      lastError.value = e
    } finally {
      ready.value = true
      loading.value = false
    }
  }

  // ✅ NEW: login (ธรรมดา ใช้ร่วมกันได้)
  const login = async (payload: { email: string; password: string }) => {
    loading.value = true
    lastError.value = null
    try {
      const res = await $fetch<LoginResponse>(`${API_BASE}/login`, {
        method: 'POST',
        body: payload,
      })

      // backend ส่ง access_token + user(role)
      setSession(res.access_token, res.user ?? null)
      return res.user ?? null
    } catch (e) {
      lastError.value = e
      throw e
    } finally {
      loading.value = false
    }
  }

  const logout = async () => {
    clearSession()
    ready.value = true
    await navigateTo('/')
  }

  return {
    token,
    user,
    ready,
    loading,
    lastError,
    isLoggedIn,
    role,
    isInstructor,
    isAdmin,
    init,
    setSession,
    login, // ✅ เพิ่ม
    logout,
  }
}
