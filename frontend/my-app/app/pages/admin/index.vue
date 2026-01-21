<script setup lang="ts">
definePageMeta({ layout: 'admin', middleware: ['admin'] })

/** ---------------------------
 * Types
 * --------------------------*/
type StatKey = 'revenueToday' | 'newOrders' | 'totalUsers' | 'totalCourses'
type OrderStatus = 'paid' | 'pending' | 'failed'

type AdminStats = Record<StatKey, number> & {
  delta: Record<StatKey, number> // percent change e.g. 0.12 = +12%
}

type RecentOrder = {
  id: string
  buyer: string
  courseTitle: string
  amount: number
  status: OrderStatus
  createdAt: string // ISO
}

/** ---------------------------
 * Cookies (logout ให้ครบ)
 * --------------------------*/
const role = useCookie<string | null>('auth_role')
const token = useCookie<string | null>('auth_token') // ถ้ามี
const refresh = useCookie<string | null>('auth_refresh') // ถ้ามี

const loggingOut = ref(false)
const logout = async () => {
  loggingOut.value = true
  try {
    // ถ้ามี backend จริง: await $fetch('/api/auth/logout', { method: 'POST' })
  } finally {
    role.value = null
    token.value = null
    refresh.value = null
    loggingOut.value = false
    await navigateTo('/admin/login')
  }
}

/** ---------------------------
 * State
 * --------------------------*/
const loading = ref(true)
const error = ref<string | null>(null)

const stats = ref<AdminStats | null>(null)
const orders = ref<RecentOrder[]>([])

/** ---------------------------
 * Helpers
 * --------------------------*/
const fmtMoney = (n: number) =>
  new Intl.NumberFormat('th-TH', { style: 'currency', currency: 'THB', maximumFractionDigits: 0 }).format(n)

const fmtNumber = (n: number) =>
  new Intl.NumberFormat('th-TH', { maximumFractionDigits: 0 }).format(n)

const fmtDelta = (d: number) => {
  const sign = d > 0 ? '+' : d < 0 ? '−' : ''
  return `${sign}${Math.abs(Math.round(d * 100))}%`
}

const statusLabel = (s: OrderStatus) => {
  if (s === 'paid') return 'ชำระแล้ว'
  if (s === 'pending') return 'รอชำระ'
  return 'ล้มเหลว'
}

const statusClass = (s: OrderStatus) => {
  if (s === 'paid') return 'border-emerald-400/25 bg-emerald-500/10 text-emerald-200'
  if (s === 'pending') return 'border-amber-400/25 bg-amber-500/10 text-amber-200'
  return 'border-red-400/25 bg-red-500/10 text-red-200'
}

const isoToPretty = (iso: string) => {
  const d = new Date(iso)
  return new Intl.DateTimeFormat('th-TH', { dateStyle: 'medium', timeStyle: 'short' }).format(d)
}

/** ---------------------------
 * Cards (computed จาก stats)
 * --------------------------*/
const cards = computed(() => {
  const s = stats.value
  if (!s) return []

  return [
    {
      key: 'revenueToday',
      title: 'ยอดขายวันนี้',
      value: fmtMoney(s.revenueToday),
      delta: s.delta.revenueToday,
      hint: 'เทียบเมื่อวาน'
    },
    {
      key: 'newOrders',
      title: 'ออเดอร์ใหม่',
      value: fmtNumber(s.newOrders),
      delta: s.delta.newOrders,
      hint: 'เทียบเมื่อวาน'
    },
    {
      key: 'totalUsers',
      title: 'ผู้ใช้ทั้งหมด',
      value: fmtNumber(s.totalUsers),
      delta: s.delta.totalUsers,
      hint: '7 วันล่าสุด'
    },
    {
      key: 'totalCourses',
      title: 'คอร์สทั้งหมด',
      value: fmtNumber(s.totalCourses),
      delta: s.delta.totalCourses,
      hint: 'ทั้งหมดในระบบ'
    }
  ] as const
})

const trend7d = ref<number[]>([])
const maxTrend = computed(() => Math.max(1, ...trend7d.value))

async function fetchDashboard() {
  loading.value = true
  error.value = null

  try {
    await new Promise((r) => setTimeout(r, 450))

    stats.value = {
      revenueToday: 2450,
      newOrders: 7,
      totalUsers: 120,
      totalCourses: 18,
      delta: {
        revenueToday: 0.12,
        newOrders: -0.08,
        totalUsers: 0.05,
        totalCourses: 0.0
      }
    }

    trend7d.value = [1200, 1800, 900, 2400, 2100, 2800, 2450]

    orders.value = [
      { id: 'ORD-1092', buyer: 'Natthanon', courseTitle: 'English for Communication', amount: 999, status: 'paid', createdAt: new Date(Date.now() - 1000 * 60 * 18).toISOString() },
      { id: 'ORD-1091', buyer: 'Mew', courseTitle: 'Business English', amount: 1499, status: 'pending', createdAt: new Date(Date.now() - 1000 * 60 * 55).toISOString() },
      { id: 'ORD-1090', buyer: 'Pim', courseTitle: 'TOEIC Quick Prep', amount: 1599, status: 'paid', createdAt: new Date(Date.now() - 1000 * 60 * 110).toISOString() },
      { id: 'ORD-1089', buyer: 'Beam', courseTitle: 'Grammar Essentials', amount: 799, status: 'failed', createdAt: new Date(Date.now() - 1000 * 60 * 210).toISOString() }
    ]
  } catch (e: any) {
    error.value = e?.message || 'โหลดข้อมูลไม่สำเร็จ'
  } finally {
    loading.value = false
  }
}

onMounted(fetchDashboard)

const goTo = async (key: StatKey) => {
  if (key === 'revenueToday' || key === 'newOrders') return navigateTo('/admin/orders')
  if (key === 'totalUsers') return navigateTo('/admin/user')
  if (key === 'totalCourses') return navigateTo('/admin/courses')
}
</script>

<template>
  <div class="min-h-[calc(100vh-80px)] text-white">
    <div class="flex flex-col gap-4 md:flex-row md:items-end md:justify-between">
      <div>
        <h1 class="text-2xl font-extrabold">Dashboard</h1>
        <p class="text-white/60 mt-1">ภาพรวมหลังบ้าน • อัปเดตล่าสุดแบบเรียลไทม์ (Mock)</p>
      </div>

      <div class="flex items-center gap-2">
        <button
          class="rounded-xl px-4 py-2 font-semibold border border-white/10 bg-white/5 hover:bg-white/10 transition"
          @click="fetchDashboard"
          :disabled="loading"
        >
          ↻ Refresh
        </button>

        <button
          class="rounded-xl px-4 py-2 font-extrabold bg-white/10 hover:bg-white/15 transition disabled:opacity-50"
          @click="logout"
          :disabled="loggingOut"
        >
          {{ loggingOut ? 'Logging out...' : 'Logout' }}
        </button>
      </div>
    </div>

    <div
      v-if="error"
      class="mt-6 rounded-3xl border border-red-500/20 bg-red-500/10 p-5"
    >
      <p class="font-extrabold">โหลดข้อมูลไม่สำเร็จ</p>
      <p class="text-white/70 text-sm mt-1">{{ error }}</p>
      <button
        class="mt-4 rounded-2xl px-4 py-2 bg-white/10 hover:bg-white/15 border border-white/10 transition text-sm font-semibold"
        @click="fetchDashboard"
      >
        Retry
      </button>
    </div>

    <div class="mt-6 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      <button
        v-for="c in cards"
        :key="c.key"
        class="text-left rounded-2xl border border-white/10 bg-white/5 p-4
               hover:bg-white/10 hover:-translate-y-0.5 transition-all duration-200"
        @click="goTo(c.key as any)"
        :disabled="loading"
      >
        <div class="flex items-start justify-between gap-3">
          <div>
            <div class="text-white/60 text-sm">{{ c.title }}</div>
            <div class="text-2xl font-extrabold mt-1">
              <span v-if="loading" class="inline-block h-7 w-28 rounded-lg bg-white/10 animate-pulse" />
              <span v-else>{{ c.value }}</span>
            </div>
          </div>

          <div class="text-right">
            <div
              v-if="!loading"
              class="inline-flex items-center gap-2 rounded-full px-3 py-1 text-xs border"
              :class="c.delta > 0 ? 'border-emerald-400/25 bg-emerald-500/10 text-emerald-200'
                     : c.delta < 0 ? 'border-red-400/25 bg-red-500/10 text-red-200'
                     : 'border-white/10 bg-white/5 text-white/60'"
            >
              <span>{{ c.delta > 0 ? '▲' : c.delta < 0 ? '▼' : '—' }}</span>
              <span>{{ fmtDelta(c.delta) }}</span>
            </div>
            <div class="text-xs text-white/45 mt-2">{{ c.hint }}</div>
          </div>
        </div>

        <div class="mt-4 h-1 rounded-full bg-white/10 overflow-hidden">
          <div
            class="h-full rounded-full"
            :class="c.delta > 0 ? 'bg-emerald-400/70' : c.delta < 0 ? 'bg-red-400/70' : 'bg-white/20'"
            :style="{ width: loading ? '40%' : `${Math.min(100, Math.max(8, Math.round(Math.abs(c.delta) * 300)))}%` }"
          />
        </div>

        <p class="mt-3 text-xs text-white/45">
          คลิกเพื่อดูรายละเอียด
        </p>
      </button>
    </div>

    <div class="mt-6 grid grid-cols-1 lg:grid-cols-3 gap-4">
      <div class="lg:col-span-2 rounded-3xl border border-white/10 bg-white/5 p-5">
        <div class="flex items-end justify-between gap-4">
          <div>
            <p class="text-white/60 text-sm">Revenue Trend</p>
            <h2 class="text-lg font-extrabold mt-1">ยอดขาย 7 วันล่าสุด</h2>
          </div>
          <div class="text-xs text-white/45">
            หน่วย: THB
          </div>
        </div>

        <div class="mt-5 h-40 flex items-end gap-2">
          <div
            v-for="(v, i) in trend7d"
            :key="i"
            class="flex-1 rounded-2xl border border-white/10 bg-black/20 overflow-hidden relative group"
          >
            <div
              class="absolute inset-x-0 bottom-0 rounded-2xl bg-gradient-to-t from-pink-500/60 to-purple-400/40"
              :style="{ height: `${Math.round((v / maxTrend) * 100)}%` }"
            />
            <div class="absolute inset-0 opacity-0 group-hover:opacity-100 transition flex items-center justify-center">
              <div class="rounded-xl border border-white/10 bg-black/60 px-3 py-1 text-xs">
                {{ fmtMoney(v) }}
              </div>
            </div>
          </div>

          <div v-if="loading" class="absolute">
          </div>
        </div>

        <p class="mt-4 text-xs text-white/45">
          *กราฟนี้เป็น UI mock — พร้อมเปลี่ยนเป็นข้อมูลจริงจาก API
        </p>
      </div>

      <div class="rounded-3xl border border-white/10 bg-white/5 p-5">
        <div class="flex items-end justify-between gap-4">
          <div>
            <p class="text-white/60 text-sm">Recent</p>
            <h2 class="text-lg font-extrabold mt-1">ออเดอร์ล่าสุด</h2>
          </div>
          <NuxtLink
            to="/admin/orders"
            class="text-sm font-semibold text-pink-200 hover:text-pink-100 transition"
          >
            ดูทั้งหมด →
          </NuxtLink>
        </div>

        <div class="mt-4 space-y-3">
          <div
            v-for="o in orders"
            :key="o.id"
            class="rounded-2xl border border-white/10 bg-black/20 p-4"
          >
            <div class="flex items-start justify-between gap-3">
              <div class="min-w-0">
                <p class="font-extrabold truncate">{{ o.id }}</p>
                <p class="text-sm text-white/70 truncate">
                  {{ o.buyer }} • {{ o.courseTitle }}
                </p>
                <p class="text-xs text-white/45 mt-1">{{ isoToPretty(o.createdAt) }}</p>
              </div>

              <div class="text-right shrink-0">
                <p class="font-extrabold">{{ fmtMoney(o.amount) }}</p>
                <span class="mt-2 inline-flex text-[11px] rounded-full px-2 py-1 border"
                      :class="statusClass(o.status)">
                  {{ statusLabel(o.status) }}
                </span>
              </div>
            </div>
          </div>

          <div v-if="!orders.length && !loading" class="text-white/60 text-sm text-center py-8">
            ยังไม่มีออเดอร์
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
