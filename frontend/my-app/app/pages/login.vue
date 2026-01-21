<template>
  <div class="min-h-screen flex items-center justify-center p-6 relative overflow-hidden bg-gray-100">
    <div class="absolute inset-0 bg-gradient-to-br from-pink-100 via-white to-pink-200"></div>
    <div class="pointer-events-none absolute -top-32 -left-32 h-[520px] w-[520px] rounded-full bg-pink-400/25 blur-3xl animate-blob1"></div>
    <div class="pointer-events-none absolute -bottom-40 -right-40 h-[520px] w-[520px] rounded-full bg-purple-400/20 blur-3xl animate-blob2"></div>
    <div class="pointer-events-none absolute inset-0 opacity-[0.06] mix-blend-overlay noise"></div>

    <div
      class="relative w-full max-w-6xl bg-white rounded-3xl overflow-hidden
             border border-black/5 shadow-[0_30px_80px_-50px_rgba(0,0,0,0.35)]
             grid grid-cols-1 lg:grid-cols-2 animate-pop"
    >
      <div class="px-8 py-10 lg:px-12 lg:py-14">
        <div class="flex items-center gap-2 text-sm font-semibold text-gray-700">
          <span class="w-9 h-9 rounded-xl bg-pink-100 flex items-center justify-center font-extrabold text-pink-600">L</span>
          LernC
        </div>

        <h1 class="mt-8 text-4xl font-extrabold leading-tight text-gray-900">Welcome back 👋</h1>
        <p class="mt-3 text-gray-500 text-sm">เข้าสู่ระบบเพื่อเรียนอย่างต่อ!!</p>

        <form class="mt-6 space-y-4" @submit.prevent="onLogin">
          <UInput v-model="email" type="email" placeholder="Enter your email" :ui="inputUI" />
          <UInput v-model="password" type="password" placeholder="Enter your password" :ui="inputUI" />

          <div class="mt-4 flex items-center justify-between">
            <label class="flex items-center gap-2 text-sm text-gray-600">
              <input type="checkbox" v-model="remember" class="accent-pink-500" />
              Remember me
            </label>

            <NuxtLink to="/forgot-password" class="text-sm font-semibold text-pink-600 hover:underline">
              Forgot password?
            </NuxtLink>
          </div>

          <UButton
            type="submit"
            :disabled="loading"
            class="mt-7 w-full rounded-xl py-3 font-semibold bg-gray-900 text-white hover:bg-black
                   hover:-translate-y-0.5 hover:shadow-lg transition-all duration-200 active:scale-[0.98]"
          >
            {{ loading ? 'Signing in...' : 'Sign in' }}
          </UButton>

          <p v-if="error" class="text-sm text-red-600 font-semibold">{{ error }}</p>
        </form>

        <p class="mt-5 text-sm text-gray-500">
          Don’t have an account?
          <NuxtLink to="/register" class="font-semibold text-pink-600 hover:underline">Create one</NuxtLink>
        </p>
      </div>

      <div class="relative hidden lg:block p-8">
        <div class="absolute inset-0 lg:rounded-r-3xl bg-gradient-to-br from-pink-200 via-pink-300 to-purple-300"></div>
        <div class="absolute -top-24 -left-24 h-72 w-72 rounded-full bg-white/35 blur-3xl"></div>
        <div class="absolute -bottom-24 -right-24 h-72 w-72 rounded-full bg-pink-500/25 blur-3xl"></div>
        <div class="relative h-full flex flex-col justify-center gap-6 px-10">
          <div class="rounded-3xl bg-white/55 backdrop-blur-xl border border-white/40 p-8 shadow-xl shadow-pink-500/10 animate-float">
            <p class="text-2xl font-extrabold text-pink-700 leading-snug">“Learning feels lighter, faster, and more fun.”</p>
          </div>
          <div class="rounded-3xl bg-white/45 backdrop-blur-xl border border-white/35 p-6 shadow-lg shadow-purple-500/10 animate-float2">
            <p class="text-xs font-semibold text-gray-700">THIS WEEK</p>
            <p class="mt-2 text-4xl font-extrabold text-gray-900">+6 hrs</p>
            <p class="mt-1 text-sm text-gray-700">learning streak</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

definePageMeta({ layout: 'default' })

const route = useRoute()

const email = ref('')
const password = ref('')
const remember = ref(false)

const loading = ref(false)
const error = ref('')

const { request, token } = useApi()
const auth = useAuth() // ✅ เพิ่ม

const inputUI = {
  base:
    'rounded-xl bg-white border border-gray-200 px-4 py-3 ' +
    'text-gray-900 placeholder:text-gray-400 ' +
    'focus:ring-2 focus:ring-pink-200 focus:border-pink-400 transition'
}

const onLogin = async () => {
  error.value = ''
  if (!email.value || !password.value) {
    error.value = 'กรอกอีเมลและรหัสผ่านก่อนนะ'
    return
  }

  loading.value = true
  try {
    const res: any = await request('/auth/login', {
      method: 'POST',
      body: { email: email.value, password: password.value }
    })

    const access = res?.access_token || res?.token || res?.accessToken
    if (!access) throw new Error('No token returned from /auth/login')

    // ✅ token ที่ useApi ใช้อยู่
    token.value = access

    // ✅ user จาก login (backend ของคุณส่ง user + role แล้ว)
    const userFromLogin = res?.user || null

    // ✅ เซ็ตให้ useAuth (จะทำให้ navbar เปลี่ยนทันที)
    auth.setSession(access, userFromLogin)

    // ✅ ถ้าไม่มี user หรือไม่มี role → ไปดึง /auth/me เติมให้ครบ
    if (!userFromLogin?.role) {
      auth.ready.value = false
      await auth.init()
    }

    if (process.client) {
      localStorage.setItem('remember_me', remember.value ? '1' : '0')
    }

    // ✅ Redirect ตาม role
    const role = String(auth.user.value?.role || userFromLogin?.role || 'user')

    // ถ้ามี next มาก่อน (เช่นโดน middleware เด้งมา) ให้เคารพ next ก่อน
    const next = (route.query.next as string) || ''

    // กรณีเข้าหน้า instructor/admin แล้วถูกเด้งมา login
    if (next) {
      await navigateTo(next)
      return
    }

    if (role === 'admin') {
      await navigateTo('/admin/dashboard')
      return
    }

    if (role === 'instructor') {
      await navigateTo('/instructor')
      return
    }

    // user ปกติ
    await navigateTo('/my-courses') // หรือ '/' แล้วแต่คุณ
  } catch (e: any) {
    error.value =
      e?.data?.detail ||
      e?.response?._data?.detail ||
      e?.message ||
      'อีเมลหรือรหัสผ่านไม่ถูกต้อง'
  } finally {
    loading.value = false
  }
}

</script>


<style scoped>
@keyframes pop { 0% { opacity: 0; transform: translateY(14px) scale(0.98);} 60%{opacity:1;transform:translateY(0) scale(1.01);} 100%{transform:translateY(0) scale(1);} }
.animate-pop { animation: pop 650ms cubic-bezier(0.2, 0.9, 0.2, 1) both; }
@keyframes floaty { 0%{transform:translateY(0);} 50%{transform:translateY(-10px);} 100%{transform:translateY(0);} }
.animate-float { animation: floaty 6s ease-in-out infinite; }
.animate-float2 { animation: floaty 7s ease-in-out infinite; animation-delay: 0.2s; }
@keyframes blob1 { 0%{transform:translate(0,0) scale(1);} 50%{transform:translate(20px,18px) scale(1.05);} 100%{transform:translate(0,0) scale(1);} }
@keyframes blob2 { 0%{transform:translate(0,0) scale(1);} 50%{transform:translate(-18px,-12px) scale(1.06);} 100%{transform:translate(0,0) scale(1);} }
.animate-blob1 { animation: blob1 10s ease-in-out infinite; }
.animate-blob2 { animation: blob2 12s ease-in-out infinite; }
.noise {
  background-image:
    radial-gradient(circle at 20% 30%, rgba(0,0,0,0.6) 0.5px, transparent 0.5px),
    radial-gradient(circle at 70% 60%, rgba(0,0,0,0.6) 0.5px, transparent 0.5px),
    radial-gradient(circle at 40% 80%, rgba(0,0,0,0.6) 0.5px, transparent 0.5px);
  background-size: 120px 120px, 140px 140px, 160px 160px;
}
</style>
