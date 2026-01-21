<template>
  <div class="min-h-screen bg-black text-white">
    <!-- background glow -->
    <div class="pointer-events-none fixed inset-0 overflow-hidden">
      <div class="absolute -top-40 -left-40 h-[520px] w-[520px] rounded-full bg-pink-500/20 blur-3xl"></div>
      <div class="absolute -bottom-40 -right-40 h-[520px] w-[520px] rounded-full bg-purple-500/20 blur-3xl"></div>
    </div>

    <div class="relative max-w-7xl mx-auto px-6 py-8">
      <header class="flex items-center justify-between">
        <div class="flex items-center gap-3">
          <div class="h-10 w-10 rounded-2xl bg-white/10 border border-white/10 flex items-center justify-center font-extrabold">
            I
          </div>
          <div>
            <p class="text-sm text-white/60">Instructor Portal</p>
            <p class="font-extrabold leading-tight">LaernC</p>
          </div>
        </div>

        <div class="flex items-center gap-2">
          <NuxtLink
            to="/instructor"
            class="rounded-xl px-3 py-2 text-sm font-semibold border border-white/10 bg-white/5 hover:bg-white/10 transition"
          >
            Dashboard
          </NuxtLink>

          <NuxtLink
            to="/instructor/courses"
            class="rounded-xl px-3 py-2 text-sm font-semibold border border-white/10 bg-white/5 hover:bg-white/10 transition"
          >
            My Courses
          </NuxtLink>

          <button
            class="rounded-xl px-3 py-2 text-sm font-extrabold bg-white/10 hover:bg-white/15 transition"
            @click="logout"
          >
            Logout
          </button>
        </div>
      </header>

      <main class="mt-8">
        <slot />
      </main>
    </div>
  </div>
</template>

<script setup lang="ts">
const role = useCookie<string | null>('auth_role')
const token = useCookie<string | null>('auth_token')

const logout = async () => {
  // ล้างทุก cookie ที่เกี่ยวกับ auth
  const token = useCookie<string | null>('auth_token')
  const role = useCookie<string | null>('auth_role')

  token.value = null
  role.value = null

  // กัน cache state ของ Nuxt
  await clearNuxtState()

  // บังคับออกหน้าแรก แล้ว replace history (กด back จะไม่กลับได้)
  return navigateTo('/', { replace: true })
}

</script>
