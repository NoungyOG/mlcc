<template>
  <div class="min-h-screen text-white relative overflow-hidden">
    <!-- background -->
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
    </div>

    <div class="max-w-6xl mx-auto px-6 py-10">
      <!-- Header -->
      <div class="flex flex-col md:flex-row md:items-end md:justify-between gap-6">
        <div>
          <div class="inline-flex items-center gap-2 rounded-full border border-white/10 bg-white/[0.06] px-3 py-1 backdrop-blur-xl">
            <span class="h-2 w-2 rounded-full bg-sky-400 shadow-[0_0_18px_rgba(56,189,248,.55)]"></span>
            <span class="text-xs font-extrabold tracking-widest text-white/80 uppercase">Billing</span>
          </div>

          <h1 class="mt-4 text-4xl font-extrabold tracking-tight">
            Orders<span class="text-white/40 font-black">.</span>
          </h1>
          <p class="mt-2 text-white/60">
            ดูรายการสั่งซื้อ/ใบเสร็จ (ตอนนี้เป็นโครงไว้ก่อน เดี๋ยวค่อยเชื่อมของจริง)
          </p>
        </div>

        <div class="flex items-center gap-2">
          <NuxtLink to="/my-courses">
            <UButton
              size="sm"
              variant="outline"
              class="rounded-xl border-white/15 text-white/85 bg-white/5 hover:bg-white/10 hover:border-white/25 transition"
            >
              My Courses
            </UButton>
          </NuxtLink>

          <NuxtLink to="/profile">
            <UButton
              size="sm"
              class="rounded-xl text-white font-extrabold
                     bg-gradient-to-r from-pink-500 via-purple-500 to-sky-500
                     hover:scale-[1.02] transition"
            >
              Profile
            </UButton>
          </NuxtLink>
        </div>
      </div>

      <!-- Toolbar -->
      <div class="mt-8 grid grid-cols-1 lg:grid-cols-12 gap-4">
        <div class="lg:col-span-6">
          <UInput v-model="q" placeholder="Search by order id / item..." :ui="inputUI" />
        </div>

        <div class="lg:col-span-4 flex gap-2">
          <button class="chip-btn" :class="status === 'all' ? 'chip-btn-active' : ''" @click="status = 'all'">
            All ({{ counts.all }})
          </button>
          <button class="chip-btn" :class="status === 'paid' ? 'chip-btn-active' : ''" @click="status = 'paid'">
            Paid ({{ counts.paid }})
          </button>
          <button class="chip-btn" :class="status === 'pending' ? 'chip-btn-active' : ''" @click="status = 'pending'">
            Pending ({{ counts.pending }})
          </button>
          <button class="chip-btn" :class="status === 'refunded' ? 'chip-btn-active' : ''" @click="status = 'refunded'">
            Refunded ({{ counts.refunded }})
          </button>
        </div>

        <div class="lg:col-span-2 flex items-center justify-end gap-2">
          <span class="text-xs text-white/50">Sort</span>
          <select v-model="sortBy" class="select">
            <option value="new">Newest</option>
            <option value="old">Oldest</option>
            <option value="total">Total</option>
          </select>
        </div>
      </div>

      <!-- Skeleton -->
      <div v-if="loading" class="mt-8 card p-6">
        <div class="h-8 w-48 rounded bg-white/10 animate-pulse"></div>
        <div class="mt-4 space-y-3">
          <div v-for="i in 6" :key="i" class="h-12 rounded-xl bg-white/10 animate-pulse"></div>
        </div>
      </div>

      <!-- Empty -->
      <div v-else-if="filtered.length === 0" class="mt-10 card p-10 text-center">
        <p class="text-xl font-extrabold">ยังไม่พบออเดอร์</p>
        <p class="text-white/60 mt-2">
          ตอนนี้ยังเป็น mock mode — พอเชื่อม API แล้วรายการจะมาแสดงตรงนี้
        </p>
        <div class="mt-6 flex items-center justify-center gap-2">
          <button class="chip-btn chip-btn-active" @click="seedMock">Add mock orders</button>
          <button class="chip-btn" @click="clearMock">Clear</button>
        </div>
      </div>

      <!-- Table -->
      <div v-else class="mt-8 card p-6">
        <div class="flex items-center justify-between gap-3">
          <h2 class="text-lg font-extrabold">Order history</h2>
          <div class="text-xs text-white/50">
            Showing <span class="text-white/80 font-extrabold">{{ filtered.length }}</span> orders
          </div>
        </div>

        <div class="mt-4 overflow-x-auto">
          <table class="min-w-[860px] w-full">
            <thead>
              <tr class="text-left text-xs text-white/50">
                <th class="py-3 pr-4">Order</th>
                <th class="py-3 pr-4">Date</th>
                <th class="py-3 pr-4">Items</th>
                <th class="py-3 pr-4">Total</th>
                <th class="py-3 pr-4">Status</th>
                <th class="py-3 text-right">Action</th>
              </tr>
            </thead>

            <tbody class="divide-y divide-white/10">
              <tr v-for="o in filtered" :key="o.id" class="text-sm">
                <td class="py-4 pr-4">
                  <div class="font-extrabold text-white/90">#{{ o.id }}</div>
                  <div class="text-xs text-white/50">Payment: {{ o.method }}</div>
                </td>

                <td class="py-4 pr-4 text-white/70">
                  {{ formatDate(o.createdAt) }}
                </td>

                <td class="py-4 pr-4">
                  <div class="text-white/80 font-semibold">
                    {{ o.items[0]?.name || '-' }}
                    <span v-if="o.items.length > 1" class="text-white/50 text-xs">
                      +{{ o.items.length - 1 }} more
                    </span>
                  </div>
                  <div class="text-xs text-white/50">
                    {{ o.items.length }} item(s)
                  </div>
                </td>

                <td class="py-4 pr-4 font-extrabold">
                  ฿{{ o.total.toLocaleString() }}
                </td>

                <td class="py-4 pr-4">
                  <span class="badge" :class="badgeClass(o.status)">
                    {{ o.status }}
                  </span>
                </td>

                <td class="py-4 text-right">
                  <UButton
                    size="xs"
                    variant="outline"
                    class="rounded-xl border-white/15 text-white/85 bg-white/5 hover:bg-white/10 hover:border-white/25 transition"
                    @click="openOrder(o)"
                  >
                    View
                  </UButton>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Modal -->
      <div v-if="selected" class="fixed inset-0 z-[80]">
        <div class="absolute inset-0 bg-black/60" @click="closeOrder"></div>

        <div class="absolute inset-0 flex items-center justify-center p-6">
          <div class="w-full max-w-2xl card p-6">
            <div class="flex items-start justify-between gap-4">
              <div>
                <p class="text-xs text-white/50 font-extrabold tracking-widest">ORDER</p>
                <h3 class="text-2xl font-extrabold">#{{ selected.id }}</h3>
                <p class="mt-1 text-sm text-white/60">
                  {{ formatDate(selected.createdAt) }} • {{ selected.method }}
                </p>
              </div>

              <button class="chip-btn" @click="closeOrder">Close</button>
            </div>

            <div class="mt-5 flex items-center gap-3">
              <span class="badge" :class="badgeClass(selected.status)">
                {{ selected.status }}
              </span>
              <span class="text-sm text-white/60">
                Total: <span class="text-white/90 font-extrabold">฿{{ selected.total.toLocaleString() }}</span>
              </span>
            </div>

            <div class="mt-6 border-t border-white/10 pt-5">
              <p class="text-sm font-extrabold">Items</p>
              <div class="mt-3 space-y-3">
                <div
                  v-for="(it, idx) in selected.items"
                  :key="idx"
                  class="flex items-center justify-between rounded-2xl border border-white/10 bg-white/[0.05] px-4 py-3"
                >
                  <div>
                    <div class="font-semibold text-white/90">{{ it.name }}</div>
                    <div class="text-xs text-white/50">Qty: {{ it.qty }}</div>
                  </div>
                  <div class="font-extrabold">฿{{ it.price.toLocaleString() }}</div>
                </div>
              </div>
            </div>

            <div class="mt-6 flex items-center justify-end gap-2">
              <UButton
                size="sm"
                class="rounded-xl text-white font-extrabold
                       bg-white/10 hover:bg-white/15 border border-white/10 transition"
                @click="toastSoon"
              >
                Download receipt
              </UButton>

              <UButton
                size="sm"
                class="rounded-xl text-white font-extrabold
                       bg-gradient-to-r from-pink-500 via-purple-500 to-sky-500
                       hover:scale-[1.02] transition"
                @click="toastSoon"
              >
                Contact support
              </UButton>
            </div>
          </div>
        </div>
      </div>

      <div class="h-10"></div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, ref, watchEffect, onMounted } from 'vue'

definePageMeta({ layout: 'default' })

const auth = useAuth()
const route = useRoute()

// ✅ guard
watchEffect(() => {
  if (auth.ready.value && !auth.isLoggedIn.value) {
    navigateTo(`/login?next=${encodeURIComponent(route.fullPath)}`)
  }
})

// ✅ mock loading ให้เหมือนกำลังโหลดของจริง
const loading = ref(true)
onMounted(() => setTimeout(() => (loading.value = false), 520))

const inputUI = {
  base:
    'rounded-xl bg-white/5 border border-white/10 px-4 py-3 ' +
    'text-white placeholder:text-white/35 ' +
    'focus:ring-2 focus:ring-pink-500/25 focus:border-pink-500/40 transition'
}

type OrderStatus = 'paid' | 'pending' | 'refunded'
type OrderItem = { name: string; qty: number; price: number }
type Order = {
  id: string
  createdAt: number
  status: OrderStatus
  method: 'card' | 'promptpay'
  items: OrderItem[]
  total: number
}

// ✅ เริ่มว่างไว้ก่อน (ยังไม่เชื่อมของจริง)
const orders = ref<Order[]>([])

const q = ref('')
const status = ref<'all' | OrderStatus>('all')
const sortBy = ref<'new' | 'old' | 'total'>('new')

const counts = computed(() => {
  const all = orders.value.length
  const paid = orders.value.filter(o => o.status === 'paid').length
  const pending = orders.value.filter(o => o.status === 'pending').length
  const refunded = orders.value.filter(o => o.status === 'refunded').length
  return { all, paid, pending, refunded }
})

const filtered = computed(() => {
  const keyword = q.value.trim().toLowerCase()

  let list = orders.value.filter(o => {
    const byStatus = status.value === 'all' || o.status === status.value
    const hay = [
      o.id,
      o.method,
      o.status,
      ...o.items.map(i => i.name)
    ].join(' ').toLowerCase()
    const match = !keyword || hay.includes(keyword)
    return byStatus && match
  })

  if (sortBy.value === 'new') list = list.slice().sort((a, b) => b.createdAt - a.createdAt)
  else if (sortBy.value === 'old') list = list.slice().sort((a, b) => a.createdAt - b.createdAt)
  else list = list.slice().sort((a, b) => b.total - a.total)

  return list
})

const selected = ref<Order | null>(null)
const openOrder = (o: Order) => (selected.value = o)
const closeOrder = () => (selected.value = null)

const formatDate = (ts: number) => {
  const d = new Date(ts)
  return d.toLocaleString('th-TH', { year: 'numeric', month: 'short', day: '2-digit', hour: '2-digit', minute: '2-digit' })
}

const badgeClass = (s: OrderStatus) => {
  if (s === 'paid') return 'badge-paid'
  if (s === 'pending') return 'badge-pending'
  return 'badge-refunded'
}

// ✅ ปุ่มเพิ่ม mock (ไว้เดโม)
const seedMock = () => {
  orders.value = [
    {
      id: 'A10231',
      createdAt: Date.now() - 1000 * 60 * 20,
      status: 'paid',
      method: 'promptpay',
      items: [
        { name: 'English Speaking Essentials', qty: 1, price: 499 },
        { name: 'UI/UX Starter Pack', qty: 1, price: 599 }
      ],
      total: 1098
    },
    {
      id: 'A10218',
      createdAt: Date.now() - 1000 * 60 * 60 * 26,
      status: 'pending',
      method: 'card',
      items: [{ name: 'Nuxt 3 + REST API (Practical)', qty: 1, price: 899 }],
      total: 899
    },
    {
      id: 'A10177',
      createdAt: Date.now() - 1000 * 60 * 60 * 24 * 6,
      status: 'refunded',
      method: 'card',
      items: [{ name: 'Branding Basics', qty: 1, price: 399 }],
      total: 399
    }
  ]
}

const clearMock = () => {
  orders.value = []
  selected.value = null
}

const toastSoon = () => {
  if (process.client) alert('ยังไม่เชื่อมระบบจริง — เดี๋ยวค่อยทำต่อครับ')
}
</script>

<style scoped>
.card{
  border-radius: 24px;
  border: 1px solid rgba(255,255,255,0.10);
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(18px);
  box-shadow: 0 30px 120px -90px rgba(0,0,0,0.9);
}

.chip-btn{
  padding: 10px 12px;
  border-radius: 999px;
  border: 1px solid rgba(255,255,255,0.10);
  background: rgba(255,255,255,0.05);
  color: rgba(255,255,255,0.75);
  font-size: 12px;
  font-weight: 900;
  transition: all .15s ease;
  white-space: nowrap;
}
.chip-btn:hover{ background: rgba(255,255,255,0.08); color: rgba(255,255,255,0.9); }
.chip-btn-active{
  background: linear-gradient(135deg, rgba(236,72,153,.22), rgba(56,189,248,.10));
  border-color: rgba(236,72,153,.25);
  color: rgba(255,255,255,0.95);
}

.select{
  width: 100%;
  border-radius: 12px;
  border: 1px solid rgba(255,255,255,0.10);
  background: rgba(255,255,255,0.06);
  color: rgba(255,255,255,0.85);
  padding: 10px 12px;
  outline: none;
}
.select:focus{
  border-color: rgba(236,72,153,.35);
  box-shadow: 0 0 0 3px rgba(236,72,153,.12);
}

.badge{
  display:inline-flex;
  align-items:center;
  padding: 6px 10px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 900;
  letter-spacing:.02em;
}
.badge-paid{
  color: rgba(255,255,255,0.92);
  background: rgba(52,211,153,.16);
  border: 1px solid rgba(52,211,153,.25);
}
.badge-pending{
  color: rgba(255,255,255,0.92);
  background: rgba(251,191,36,.14);
  border: 1px solid rgba(251,191,36,.22);
}
.badge-refunded{
  color: rgba(255,255,255,0.92);
  background: rgba(248,113,113,.14);
  border: 1px solid rgba(248,113,113,.22);
}

.noise{
  background-image:
    radial-gradient(circle at 20% 30%, rgba(255,255,255,0.18) 0.6px, transparent 0.6px),
    radial-gradient(circle at 70% 60%, rgba(255,255,255,0.14) 0.6px, transparent 0.6px),
    radial-gradient(circle at 40% 80%, rgba(255,255,255,0.12) 0.6px, transparent 0.6px);
  background-size: 120px 120px, 140px 140px, 160px 160px;
}
</style>
    