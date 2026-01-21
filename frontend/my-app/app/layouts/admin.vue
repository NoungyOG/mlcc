<script setup lang="ts">
const router = useRouter()

const nav = [
  { label: 'Dashboard', to: '/admin' },
  { label: 'Courses', to: '/admin/courses' },
  { label: 'Categories', to: '/admin/categories' },
  { label: 'Orders', to: '/admin/orders' },
  { label: 'Users', to: '/admin/users' },
  { label: 'Coupons', to: '/admin/coupons' },
  { label: 'Reports', to: '/admin/reports' },
  { label: 'Approvals', to: '/admin/approvals' }
]

const q = ref('')

function logoutAdmin() {
  localStorage.removeItem('auth_role')
  router.push('/')
}
</script>

<template>
  <div class="min-h-screen bg-[#070B14] text-white">
    <!-- Topbar -->
    <header class="sticky top-0 z-50 border-b border-white/10 bg-black/50 backdrop-blur-xl">
      <div class="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between">
        <div class="flex items-center gap-3">
          <div class="h-10 w-10 rounded-2xl bg-pink-500/20 border border-pink-500/30 flex items-center justify-center font-extrabold">
            A
          </div>
          <div class="leading-tight">
            <div class="font-extrabold">Seller Centre</div>
            <div class="text-xs text-white/50">Admin Panel</div>
          </div>
        </div>

        <div class="hidden md:flex items-center gap-3">
          <div class="relative">
            <input
              v-model="q"
              placeholder="Search courses, orders, users..."
              class="w-[360px] rounded-2xl bg-white/10 border border-white/10 px-4 py-2.5 outline-none focus:border-pink-500/60"
            />
            <div class="absolute right-3 top-1/2 -translate-y-1/2 text-white/40 text-sm">⌘K</div>
          </div>

          <button class="rounded-2xl px-4 py-2 bg-white/10 hover:bg-white/15 border border-white/10">
            🔔
          </button>

          <button
            class="rounded-2xl px-4 py-2 bg-white/10 hover:bg-white/15 border border-white/10"
            @click="logoutAdmin"
          >
            ออกจากหลังบ้าน
          </button>
        </div>
      </div>
    </header>

    <!-- Body -->
    <div class="max-w-7xl mx-auto px-6 py-6 grid grid-cols-1 lg:grid-cols-[260px_1fr] gap-6">
      <!-- Sidebar -->
      <aside class="rounded-3xl border border-white/10 bg-white/[0.05] p-3">
        <nav class="space-y-2">
          <NuxtLink
            v-for="item in nav"
            :key="item.to"
            :to="item.to"
            class="admin-link"
          >
            {{ item.label }}
          </NuxtLink>
        </nav>
      </aside>

      <!-- Content -->
      <main class="rounded-3xl border border-white/10 bg-white/[0.05] p-6">
        <slot />
      </main>
    </div>
  </div>
</template>

<style scoped>
.admin-link {
  display: block;
  padding: 10px 12px;
  border-radius: 16px;
  border: 1px solid rgba(255,255,255,.08);
  background: rgba(255,255,255,.06);
  transition: .2s;
  font-weight: 700;
}
.admin-link:hover { background: rgba(255,255,255,.10); }
.router-link-active { border-color: rgba(236, 72, 153, .45); background: rgba(236,72,153,.10); }
</style>
