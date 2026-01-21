<script setup lang="ts">
definePageMeta({ layout: 'admin-blank' })

const router = useRouter()
const route = useRoute()

const code = ref('')
const error = ref('')

// ✅ ใช้ cookie แทน localStorage (middleware อ่านได้)
const role = useCookie<string | null>('auth_role', {
  sameSite: 'lax',
  secure: process.env.NODE_ENV === 'production'
})

const loginAdmin = async () => {
  error.value = ''

  if (!code.value.trim()) {
    error.value = 'กรุณาใส่รหัส'
    return
  }

  // MVP: รหัสหลังบ้านแบบง่าย
  if (code.value.trim() === 'ADMIN-1234') {
    role.value = 'admin'

    // ✅ ถ้ามี next ให้กลับไปหน้าที่กำลังจะเข้า
    const next = (route.query.next as string) || '/admin'
    await router.push(next)
  } else {
    error.value = 'รหัสไม่ถูกต้อง'
  }
}

watch(code, () => {
  if (error.value) error.value = ''
})
</script>

<template>
  <div class="min-h-screen bg-black text-white flex items-center justify-center p-6">
    <div
      class="w-full max-w-md rounded-2xl border border-white/10 bg-white/[0.06] backdrop-blur-xl p-6"
    >
      <h1 class="text-2xl font-extrabold">Admin / Seller Centre</h1>
      <p class="text-white/60 mt-1 text-sm">ใส่รหัสหลังบ้านเพื่อเข้าใช้งาน</p>

      <div class="mt-6 space-y-3">
        <input
          v-model="code"
          type="password"
          placeholder="Admin Code"
          class="w-full rounded-2xl bg-white/10 border border-white/10 px-4 py-3 outline-none
                 focus:border-pink-500/60"
          @keydown.enter="loginAdmin"
        />

        <button
          class="w-full rounded-2xl px-4 py-3 bg-pink-500 hover:bg-pink-600 text-black font-extrabold transition"
          @click="loginAdmin"
        >
          เข้าหลังบ้าน
        </button>

        <p v-if="error" class="text-red-400 text-sm">{{ error }}</p>
      </div>

      <div class="mt-5 text-xs text-white/40">
        *ตอนนี้เป็น MVP ใช้ code ใน cookie — ต่อไปค่อยเชื่อม backend เป็น JWT/Role ได้
      </div>
    </div>
  </div>
</template>
