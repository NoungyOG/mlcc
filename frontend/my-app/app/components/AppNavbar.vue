<template>
  <header class="sticky top-0 z-50">
    <nav
      class="h-16 px-6 flex items-center justify-between
             bg-black/70 text-white backdrop-blur-xl
             border-b border-white/10
             shadow-[0_10px_30px_-20px_rgba(0,0,0,0.75)]"
    >
      <!-- Left -->
      <div class="flex items-center gap-8">
        <NuxtLink
          to="/"
          class="font-extrabold text-2xl tracking-tight
                 text-white hover:text-pink-200 transition"
        >
          LaernC
        </NuxtLink>

        <!-- Desktop menu -->
        <div class="hidden md:flex items-center gap-2 text-[15px] font-semibold">
          <!-- Courses Mega Menu -->
          <div class="relative group">
            <button
              class="flex items-center gap-2 px-3 py-2 rounded-xl
                     border border-transparent
                     hover:border-white/10 hover:bg-white/5 transition"
            >
              <span class="text-white/90">Courses</span>
              <span class="text-sm opacity-70 group-hover:rotate-180 transition-transform">▾</span>
            </button>

            <!-- ✅ Dropdown (เหลือ 2 ช่อง: English + Design) -->
            <div
              class="absolute left-0 top-full mt-3 w-[560px]
                     rounded-3xl bg-black/75 backdrop-blur-2xl
                     shadow-[0_30px_120px_-80px_rgba(0,0,0,0.9)]
                     border border-white/10
                     p-6 opacity-0 invisible translate-y-2
                     group-hover:opacity-100 group-hover:visible group-hover:translate-y-0
                     transition-all duration-200 z-50"
            >
              <!-- subtle glow -->
              <div
                class="pointer-events-none absolute -inset-24 opacity-60"
                style="background: radial-gradient(520px circle at 20% 10%, rgba(236,72,153,.18), transparent 60%),
                                  radial-gradient(520px circle at 85% 70%, rgba(56,189,248,.12), transparent 60%);"
              />

              <div class="relative grid grid-cols-2 gap-6">
                <!-- Column: Language Learning (เหลืออังกฤษอย่างเดียว) -->
                <div
                  class="rounded-2xl p-4 border border-white/10 bg-white/5
                         hover:bg-white/10 hover:border-white/15 transition"
                >
                  <p class="font-extrabold mb-3 text-pink-200 text-xs tracking-widest uppercase">
                    Language Learning
                  </p>
                  <ul class="space-y-2">
                    <li>
                      <NuxtLink
                        to="/courses/english"
                        class="block rounded-xl px-3 py-2 hover:bg-white/10 transition"
                      >
                        <div class="text-white/90 font-semibold">ภาษาอังกฤษ</div>
                        <p class="text-xs text-white/60">พูด ฟัง อ่าน เขียน ให้มั่นใจ</p>
                      </NuxtLink>
                    </li>
                  </ul>
                </div>

                <!-- Column: Design -->
                <div
                  class="rounded-2xl p-4 border border-white/10 bg-white/5
                         hover:bg-white/10 hover:border-white/15 transition"
                >
                  <p class="font-extrabold mb-3 text-pink-200 text-xs tracking-widest uppercase">
                    Design
                  </p>
                  <ul class="space-y-2">
                    <li>
                      <NuxtLink
                        to="/courses/uiux"
                        class="block rounded-xl px-3 py-2 hover:bg-white/10 transition"
                      >
                        <div class="text-white/90 font-semibold">UI / UX</div>
                        <p class="text-xs text-white/60">ออกแบบประสบการณ์ผู้ใช้</p>
                      </NuxtLink>
                    </li>
                    <li>
                      <NuxtLink
                        to="/courses/figma"
                        class="block rounded-xl px-3 py-2 hover:bg-white/10 transition"
                      >
                        <div class="text-white/90 font-semibold">Figma</div>
                        <p class="text-xs text-white/60">ทำงานออกแบบให้เร็วและสวย</p>
                      </NuxtLink>
                    </li>
                    <li>
                      <NuxtLink
                        to="/courses/branding"
                        class="block rounded-xl px-3 py-2 hover:bg-white/10 transition"
                      >
                        <div class="text-white/90 font-semibold">Branding</div>
                        <p class="text-xs text-white/60">สร้างภาพลักษณ์ให้โดดเด่น</p>
                      </NuxtLink>
                    </li>
                  </ul>
                </div>
              </div>

              <!-- Footer -->
              <div class="relative mt-6 pt-4 border-t border-white/10 flex justify-between items-center">
                <p class="text-sm text-white/60">
                  เรียนได้ทุกที่ ทุกเวลา
                </p>
                <NuxtLink
                  to="/courses"
                  class="text-pink-200 font-bold hover:underline"
                >
                  ดูคอร์สทั้งหมด →
                </NuxtLink>
              </div>
            </div>
          </div>

          <!-- Other menu -->
          <NuxtLink
            to="/about"
            class="px-3 py-2 rounded-xl
                   border border-transparent
                   text-white/80 hover:text-white
                   hover:border-white/10 hover:bg-white/5 transition"
          >
            About
          </NuxtLink>
        </div>
      </div>

      <!-- Right -->
      <div class="flex items-center gap-3">
        <!-- Shop -->
        <NuxtLink
          to="/cart"
          class="hidden sm:inline-flex items-center gap-2 px-3 py-2 rounded-xl
                 border border-transparent
                 hover:border-white/10 hover:bg-white/5 transition"
        >
          <span class="text-white/85 font-semibold">Shop</span>

          <span
            v-if="cartCount > 0"
            class="relative inline-flex items-center justify-center min-w-[18px] h-[18px] px-1
                   rounded-full text-[11px] font-extrabold
                   bg-pink-500 text-white shadow-sm
                   motion-safe:animate-badgePop"
          >
            {{ cartCount }}
            <span
              class="pointer-events-none absolute inset-0 rounded-full blur-md opacity-60"
              style="background: radial-gradient(circle at 30% 30%, rgba(236,72,153,.65), transparent 60%);"
            />
          </span>
        </NuxtLink>

        <!-- ✅ รอ init -->
        <template v-if="!auth.ready.value && auth.loading?.value">
          <div class="h-8 w-28 rounded-xl bg-white/10 animate-pulse"></div>
        </template>

        <!-- ✅ NOT LOGGED IN -->
        <template v-else-if="!isLoggedIn">
          <NuxtLink to="/login">
            <UButton
              size="xs"
              variant="outline"
              class="rounded-xl border-white/20 text-white/85
                     bg-white/5 hover:bg-white/10 hover:border-white/30
                     transition-all duration-200"
            >
              Sign in
            </UButton>
          </NuxtLink>

          <NuxtLink to="/register">
            <UButton
              size="xs"
              class="rounded-xl text-white font-extrabold
                     bg-gradient-to-r from-pink-500 via-purple-500 to-sky-500
                     shadow-lg shadow-pink-500/15
                     hover:shadow-pink-500/25 hover:scale-[1.03]
                     transition-all duration-200"
            >
              Sign up
            </UButton>
          </NuxtLink>
        </template>

        <!-- ✅ LOGGED IN -->
        <template v-else>
          <NuxtLink
            to="/my-courses/index"
            class="hidden sm:inline-flex items-center gap-2 px-3 py-2 rounded-xl
                   border border-transparent
                   text-white/85 hover:text-white
                   hover:border-white/10 hover:bg-white/5 transition"
          >
            <span class="font-semibold">My Courses</span>
          </NuxtLink>

          <details ref="accountMenuEl" class="relative">
            <summary
              class="list-none cursor-pointer select-none
                     inline-flex items-center gap-3 px-3 py-2 rounded-xl
                     border border-transparent
                     hover:border-white/10 hover:bg-white/5 transition"
            >
              <span class="relative">
                <span
                  class="pointer-events-none absolute -inset-1 rounded-xl blur-md opacity-70"
                  style="background: linear-gradient(135deg, rgba(236,72,153,.55), rgba(168,85,247,.35), rgba(56,189,248,.45));"
                />
                <span
                  class="relative h-8 w-8 rounded-xl overflow-hidden
                         bg-white/10 border border-white/10
                         flex items-center justify-center"
                >
                  <img
                    v-if="avatarSrc"
                    :src="avatarSrc"
                    class="h-full w-full object-cover"
                    @error="avatarBroken = true"
                  />
                  <span v-else class="text-white/80 text-xs font-extrabold">
                    {{ initials }}
                  </span>
                </span>
              </span>

              <span class="hidden md:block text-sm font-semibold text-white/85">
                {{ user?.name || 'Account' }}
              </span>

              <span class="text-sm opacity-70">▾</span>
            </summary>

            <div
              class="absolute right-0 mt-3 w-56 rounded-2xl border border-white/10
                     bg-black/80 backdrop-blur-2xl
                     shadow-[0_30px_80px_-50px_rgba(0,0,0,0.9)]
                     p-2 z-50"
            >
              <NuxtLink
                to="/profile"
                class="block px-3 py-2 rounded-xl text-white/85 hover:text-white
                       hover:bg-white/10 transition"
              >
                Profile
              </NuxtLink>

              <NuxtLink
                to="/orders"
                class="block px-3 py-2 rounded-xl text-white/85 hover:text-white
                       hover:bg-white/10 transition"
              >
                Orders
              </NuxtLink>

              <div class="my-2 border-t border-white/10"></div>

              <button
                type="button"
                class="w-full text-left px-3 py-2 rounded-xl
                       text-pink-200 hover:text-white
                       hover:bg-pink-500/15 transition"
                @click="handleLogout"
              >
                Logout
              </button>
            </div>
          </details>
        </template>
      </div>
    </nav>
  </header>
</template>

<script setup lang="ts">
import { computed, ref, watch, onMounted } from 'vue'
import { useRoute } from 'vue-router'

/** ✅ Cart */
const cart = useCart()
const cartCount = computed(() => {
  return (cart.count?.value ?? cart.items.value.reduce((s, it) => s + (it.qty || 0), 0))
})

/** ✅ Auth */
const auth = useAuth()

onMounted(async () => {
  await auth.init()
})

const user = computed(() => auth.user.value)
const isLoggedIn = computed(() => auth.isLoggedIn.value)

const initials = computed(() => {
  const name = user.value?.name?.trim() || ''
  if (!name) return 'ME'
  const parts = name.split(/\s+/).slice(0, 2)
  return parts.map(p => (p?.[0] || '').toUpperCase()).join('')
})

/** ✅ Avatar src + fallback when broken */
const avatarBroken = ref(false)

const avatarSrc = computed(() => {
  if (avatarBroken.value) return ''
  const url = user.value?.avatarUrl?.trim() || ''
  return url
})

watch(
  () => user.value?.avatarUrl,
  () => {
    avatarBroken.value = false
  }
)

/** ปิด dropdown เวลาเปลี่ยนหน้า */
const accountMenuEl = ref<HTMLDetailsElement | null>(null)
const route = useRoute()
watch(
  () => route.fullPath,
  () => {
    if (accountMenuEl.value) accountMenuEl.value.open = false
  }
)

const handleLogout = async () => {
  try {
    await auth.logout()
  } finally {
    if (accountMenuEl.value) accountMenuEl.value.open = false
    await navigateTo('/')
  }
}
</script>

<style scoped>
@keyframes badgePop {
  0% { transform: scale(.85); }
  60% { transform: scale(1.12); }
  100% { transform: scale(1); }
}
.motion-safe\:animate-badgePop {
  animation: badgePop .22s ease-out;
}
</style>
