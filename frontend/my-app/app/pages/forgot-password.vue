<template>
  <div class="min-h-screen bg-black text-white flex items-center justify-center px-6">
    <div class="w-full max-w-md rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl p-6">
      <h1 class="text-2xl font-extrabold">Forgot password</h1>
      <p class="text-white/60 mt-2">ใส่อีเมล แล้วเราจะส่งลิงก์รีเซ็ตรหัสผ่านให้</p>

      <form class="mt-6 space-y-3" @submit.prevent="onSubmit">
        <input
          v-model="email"
          type="email"
          placeholder="Email"
          class="w-full rounded-2xl bg-white/5 border border-white/10 px-4 py-3 outline-none"
        />

        <button
          class="w-full rounded-2xl py-3 font-extrabold text-white
                 bg-gradient-to-r from-pink-500 via-purple-500 to-sky-500"
          :disabled="loading"
        >
          {{ loading ? 'Sending...' : 'Send reset link' }}
        </button>

        <p v-if="msg" class="text-sm text-emerald-300">{{ msg }}</p>
        <p v-if="err" class="text-sm text-red-300">{{ err }}</p>
      </form>
    </div>
  </div>
</template>

<script setup lang="ts">
const auth = useAuth()
const email = ref('')
const loading = ref(false)
const msg = ref('')
const err = ref('')

const onSubmit = async () => {
  loading.value = true
  msg.value = ''
  err.value = ''
  try {
    await auth.requestReset(email.value)
    msg.value = 'ส่งลิงก์รีเซ็ตแล้ว ✅ (ตรวจ inbox / spam)'
  } catch (e: any) {
    err.value = 'ส่งไม่สำเร็จ ลองใหม่อีกครั้ง'
  } finally {
    loading.value = false
  }
}
</script>
