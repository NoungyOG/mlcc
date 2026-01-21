<template>
  <div class="min-h-screen text-white relative overflow-hidden">
    <!-- Premium background -->
    <div class="fixed inset-0 -z-10">
      <div class="absolute inset-0 bg-[#05050b]"></div>
      <div
        class="absolute inset-0 opacity-70"
        style="background: radial-gradient(900px circle at 18% 22%, rgba(236,72,153,.16), transparent 60%),
                          radial-gradient(900px circle at 78% 18%, rgba(56,189,248,.14), transparent 55%),
                          radial-gradient(1100px circle at 55% 85%, rgba(168,85,247,.10), transparent 60%);"
      />
      <div class="pointer-events-none absolute -top-56 -left-56 h-[760px] w-[760px] rounded-full bg-pink-500/10 blur-3xl"></div>
      <div class="pointer-events-none absolute -bottom-56 -right-56 h-[760px] w-[760px] rounded-full bg-sky-500/10 blur-3xl"></div>
      <div class="pointer-events-none absolute inset-0 opacity-[0.06] mix-blend-overlay noise"></div>
      <!-- subtle grid -->
      <div class="pointer-events-none absolute inset-0 opacity-[0.08]"
           style="background-image: linear-gradient(rgba(255,255,255,.08) 1px, transparent 1px),
                                  linear-gradient(90deg, rgba(255,255,255,.08) 1px, transparent 1px);
                  background-size: 72px 72px;"
      />
    </div>

    <div class="max-w-6xl mx-auto px-6 py-10">
      <!-- Top bar -->
      <div class="flex flex-col md:flex-row md:items-end md:justify-between gap-6">
        <div>
          <div class="inline-flex items-center gap-2 rounded-full border border-white/10 bg-white/[0.06] px-3 py-1 backdrop-blur-xl">
            <span class="h-2 w-2 rounded-full bg-emerald-400 shadow-[0_0_18px_rgba(52,211,153,.55)]"></span>
            <span class="text-xs font-extrabold tracking-widest text-white/80 uppercase">Account</span>
          </div>

          <h1 class="mt-4 text-4xl font-extrabold tracking-tight">
            Profile
            <span class="text-white/40 font-black">.</span>
          </h1>
          <p class="mt-2 text-white/60">จัดการข้อมูลบัญชีของคุณ และปรับแต่งโปรไฟล์ให้ดูเป็นมืออาชีพ</p>

          <!-- quick stats -->
          <div class="mt-5 flex flex-wrap gap-3">
            <div class="chip">
              <span class="chip-dot bg-pink-400"></span>
              <span class="chip-label">User ID</span>
              <span class="chip-value">{{ user?.id?.slice(0, 8) || '—' }}</span>
            </div>
            <div class="chip">
              <span class="chip-dot bg-sky-400"></span>
              <span class="chip-label">Email</span>
              <span class="chip-value">{{ user?.email || '—' }}</span>
            </div>
            <div class="chip">
              <span class="chip-dot bg-emerald-400"></span>
              <span class="chip-label">Status</span>
              <span class="chip-value">Active</span>
            </div>
          </div>
        </div>

        <div class="flex items-center gap-2 md:gap-3">
          <NuxtLink to="/my-courses">
            <UButton
              size="sm"
              variant="outline"
              class="rounded-xl border-white/15 text-white/85 bg-white/5 hover:bg-white/10 hover:border-white/25 transition"
            >
              My Courses
            </UButton>
          </NuxtLink>

          <UButton
            size="sm"
            class="rounded-xl text-white font-extrabold
                   bg-gradient-to-r from-pink-500 via-purple-500 to-sky-500
                   shadow-[0_18px_60px_-25px_rgba(236,72,153,.6)]
                   hover:shadow-[0_18px_70px_-25px_rgba(56,189,248,.55)]
                   hover:scale-[1.02] transition"
            @click="onLogout"
          >
            Logout
          </UButton>
        </div>
      </div>

      <!-- Content -->
      <div class="mt-10 grid grid-cols-1 lg:grid-cols-12 gap-6">
        <!-- Left card -->
        <div class="lg:col-span-4">
          <div class="card p-6">
            <div class="flex items-center gap-4">
              <!-- Avatar ring -->
              <div class="relative">
                <div class="absolute -inset-1 rounded-[22px] blur-md opacity-70"
                     style="background: linear-gradient(135deg, rgba(236,72,153,.55), rgba(168,85,247,.35), rgba(56,189,248,.45));">
                </div>
                <div class="relative h-16 w-16 rounded-[20px] overflow-hidden bg-white/5 border border-white/10 flex items-center justify-center">
                  <img v-if="user?.avatarUrl" :src="user.avatarUrl" class="h-full w-full object-cover" />
                  <span v-else class="text-white/85 font-extrabold text-xl">
                    {{ initials }}
                  </span>
                </div>
              </div>

              <div class="min-w-0">
                <p class="text-lg font-extrabold truncate">{{ user?.name || 'Account' }}</p>
                <p class="text-white/60 text-sm truncate">{{ user?.email || '-' }}</p>
              </div>
            </div>

            <!-- Divider -->
            <div class="mt-6 h-px bg-gradient-to-r from-transparent via-white/10 to-transparent"></div>

            <!-- Profile meta -->
            <div class="mt-6 space-y-3 text-sm">
              <div class="flex items-center justify-between text-white/70">
                <span class="inline-flex items-center gap-2">
                  <span class="icon-badge">🪪</span> User ID
                </span>
                <span class="text-white/90 font-semibold">{{ user?.id || '-' }}</span>
              </div>

              <div class="flex items-center justify-between text-white/70">
                <span class="inline-flex items-center gap-2">
                  <span class="icon-badge">✉️</span> Email
                </span>
                <span class="text-white/90 font-semibold">{{ user?.email || '-' }}</span>
              </div>

              <div class="flex items-center justify-between text-white/70">
                <span class="inline-flex items-center gap-2">
                  <span class="icon-badge">✅</span> Status
                </span>
                <span class="inline-flex items-center gap-2 text-white/90 font-semibold">
                  <span class="h-2 w-2 rounded-full bg-emerald-400 shadow-[0_0_16px_rgba(52,211,153,.55)]"></span>
                  Active
                </span>
              </div>
            </div>

            <div class="mt-6 rounded-2xl border border-white/10 bg-white/[0.04] p-4">
              <p class="text-sm font-extrabold text-white/85">Tip</p>
              <p class="mt-1 text-xs text-white/55 leading-relaxed">
                ใส่ Avatar URL แล้วโปรไฟล์จะดูเป็นมืออาชีพขึ้นทันที (ต่ออัปโหลดรูปจริงได้ภายหลัง)
              </p>
            </div>
          </div>
        </div>

        <!-- Right card -->
        <div class="lg:col-span-8">
          <div class="card p-6">
            <div class="flex items-start justify-between gap-4">
              <div>
                <h2 class="text-xl font-extrabold">Account details</h2>
                <p class="text-white/60 text-sm mt-1">แก้ไขข้อมูลโปรไฟล์ และดูตัวอย่างแบบเรียลไทม์</p>
              </div>

              <div class="flex items-center gap-2">
                <span v-if="saved" class="pill-ok">Saved</span>
                <span v-else class="pill-muted">Edit mode</span>
              </div>
            </div>

            <form class="mt-6 grid grid-cols-1 md:grid-cols-2 gap-4" @submit.prevent="onSave">
              <div>
                <label class="text-sm text-white/70 font-semibold">Name</label>
                <UInput v-model="form.name" placeholder="Your name" :ui="inputUI" />
              </div>

              <div>
                <label class="text-sm text-white/70 font-semibold">Email</label>
                <UInput v-model="form.email" type="email" placeholder="Your email" :ui="inputUI" />
              </div>

              <div class="md:col-span-2">
                <label class="text-sm text-white/70 font-semibold">Avatar URL</label>
                <UInput v-model="form.avatarUrl" placeholder="https://..." :ui="inputUI" />
                <div class="mt-3 flex items-center gap-3">
                  <span class="text-xs text-white/50">Preview:</span>
                  <div class="h-8 w-8 rounded-xl overflow-hidden border border-white/10 bg-white/5 flex items-center justify-center">
                    <img v-if="form.avatarUrl" :src="form.avatarUrl" class="h-full w-full object-cover" />
                    <span v-else class="text-white/70 text-[11px] font-extrabold">{{ initialsPreview }}</span>
                  </div>
                  <span class="text-xs text-white/55">
                    จะเปลี่ยนทันทีเมื่อใส่ URL
                  </span>
                </div>
              </div>

              <div class="md:col-span-2 flex flex-wrap items-center gap-3 mt-2">
                <UButton
                  type="submit"
                  :disabled="saving"
                  class="rounded-xl px-5
                         bg-gradient-to-r from-white/12 to-white/6
                         hover:from-white/16 hover:to-white/10
                         border border-white/10
                         text-white font-extrabold transition
                         shadow-[0_20px_70px_-55px_rgba(236,72,153,.45)]"
                >
                  {{ saving ? 'Saving...' : 'Save changes' }}
                </UButton>

                <UButton
                  type="button"
                  variant="outline"
                  class="rounded-xl border-white/15 text-white/85 bg-white/5 hover:bg-white/10 hover:border-white/25 transition"
                  @click="resetForm"
                >
                  Reset
                </UButton>

                <div class="ml-auto flex items-center gap-2">
                  <span class="text-xs text-white/45">Last updated</span>
                  <span class="text-xs font-bold text-white/80">{{ lastUpdatedLabel }}</span>
                </div>

                <p v-if="err" class="w-full text-sm text-red-300 font-semibold mt-1">
                  {{ err }}
                </p>
              </div>
            </form>

            <div class="mt-8 border-t border-white/10 pt-6">
              <div class="flex items-center justify-between gap-4">
                <div>
                  <h3 class="font-extrabold">Security</h3>
                  <p class="text-sm text-white/60 mt-1">เปลี่ยนรหัสผ่าน (ทำต่อได้)</p>
                </div>

                <NuxtLink to="/forgot-password">
                  <UButton
                    size="sm"
                    variant="outline"
                    class="rounded-xl border-white/15 text-white/85 bg-white/5 hover:bg-white/10 hover:border-white/25 transition"
                  >
                    Reset password
                  </UButton>
                </NuxtLink>
              </div>

              <div class="mt-5 rounded-2xl border border-white/10 bg-white/[0.04] p-4">
                <p class="text-xs text-white/55 leading-relaxed">
                  * ตอนนี้ปุ่ม Save เป็น mock (อัปเดต state ในหน้า) — ถ้าคุณมี API จริง (PATCH /users/me)
                  บอกผมได้ เดี๋ยวผมต่อให้ยิง backend แบบสมบูรณ์
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- bottom spacing -->
      <div class="h-10"></div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, reactive, ref, watchEffect } from 'vue'

definePageMeta({ layout: 'default' })

const auth = useAuth()
const route = useRoute()

// ✅ guard: ถ้าไม่ล็อคอิน ส่งไปหน้า login
watchEffect(() => {
  if (auth.ready.value && !auth.isLoggedIn.value) {
    navigateTo(`/login?next=${encodeURIComponent(route.fullPath)}`)
  }
})

const user = computed(() => auth.user.value)

const initials = computed(() => {
  const name = user.value?.name?.trim() || ''
  if (!name) return 'ME'
  const parts = name.split(/\s+/).slice(0, 2)
  return parts.map(p => (p?.[0] || '').toUpperCase()).join('')
})

const inputUI = {
  base:
    'rounded-xl bg-white/5 border border-white/10 px-4 py-3 ' +
    'text-white placeholder:text-white/35 ' +
    'focus:ring-2 focus:ring-pink-500/25 focus:border-pink-500/40 transition'
}

// form state
const form = reactive({
  name: '',
  email: '',
  avatarUrl: ''
})

const saving = ref(false)
const err = ref('')
const saved = ref(false)
const lastUpdated = ref<Date | null>(null)

const hydrateForm = () => {
  form.name = user.value?.name || ''
  form.email = user.value?.email || ''
  form.avatarUrl = user.value?.avatarUrl || ''
}
watchEffect(() => {
  if (user.value) hydrateForm()
})

const initialsPreview = computed(() => {
  const name = form.name.trim()
  if (!name) return 'ME'
  return name.split(/\s+/).slice(0, 2).map(p => (p?.[0] || '').toUpperCase()).join('')
})

const lastUpdatedLabel = computed(() => {
  if (!lastUpdated.value) return '—'
  const d = lastUpdated.value
  const hh = String(d.getHours()).padStart(2, '0')
  const mm = String(d.getMinutes()).padStart(2, '0')
  return `${hh}:${mm}`
})

const resetForm = () => {
  err.value = ''
  saved.value = false
  hydrateForm()
}

const onSave = async () => {
  err.value = ''
  saved.value = false

  if (!form.name.trim()) {
    err.value = 'กรุณากรอกชื่อ'
    return
  }

  saving.value = true
  try {
    // ✅ mock save: อัปเดต local state ให้ UI เปลี่ยนทันที
    auth.user.value = {
      ...(auth.user.value || {}),
      name: form.name.trim(),
      email: form.email.trim(),
      avatarUrl: form.avatarUrl.trim()
    }

    lastUpdated.value = new Date()
    saved.value = true
    setTimeout(() => (saved.value = false), 1400)
  } catch (e: any) {
    err.value = e?.message || 'Save failed'
  } finally {
    saving.value = false
  }
}

const onLogout = async () => {
  await auth.logout()
}
</script>

<style scoped>
.card {
  border-radius: 24px;
  border: 1px solid rgba(255,255,255,0.10);
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(18px);
  box-shadow: 0 30px 120px -90px rgba(0,0,0,0.9);
}

.chip {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 10px 12px;
  border-radius: 999px;
  border: 1px solid rgba(255,255,255,0.10);
  background: rgba(255,255,255,0.05);
  backdrop-filter: blur(14px);
}
.chip-dot { width: 8px; height: 8px; border-radius: 999px; box-shadow: 0 0 18px rgba(255,255,255,0.25); }
.chip-label { font-size: 12px; color: rgba(255,255,255,0.55); font-weight: 800; letter-spacing: .08em; text-transform: uppercase; }
.chip-value { font-size: 12px; color: rgba(255,255,255,0.9); font-weight: 800; max-width: 240px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }

.icon-badge{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border-radius: 12px;
  border: 1px solid rgba(255,255,255,0.10);
  background: rgba(255,255,255,0.06);
}

.pill-ok{
  display: inline-flex;
  align-items: center;
  padding: 6px 10px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 900;
  color: rgba(255,255,255,0.95);
  background: linear-gradient(135deg, rgba(52,211,153,.22), rgba(56,189,248,.10));
  border: 1px solid rgba(52,211,153,.25);
}

.pill-muted{
  display: inline-flex;
  align-items: center;
  padding: 6px 10px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 900;
  color: rgba(255,255,255,0.75);
  background: rgba(255,255,255,0.05);
  border: 1px solid rgba(255,255,255,0.10);
}

.noise {
  background-image:
    radial-gradient(circle at 20% 30%, rgba(255,255,255,0.18) 0.6px, transparent 0.6px),
    radial-gradient(circle at 70% 60%, rgba(255,255,255,0.14) 0.6px, transparent 0.6px),
    radial-gradient(circle at 40% 80%, rgba(255,255,255,0.12) 0.6px, transparent 0.6px);
  background-size: 120px 120px, 140px 140px, 160px 160px;
}
</style>
