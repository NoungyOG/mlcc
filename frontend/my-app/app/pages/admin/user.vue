<template>
  <div class="min-h-screen bg-black text-white px-6 py-10">
    <div class="max-w-6xl mx-auto">
      <h1 class="text-3xl font-extrabold">Users</h1>

      <div class="mt-6 space-y-3">
        <div v-for="u in users" :key="u.id" class="card">
          <div class="flex items-center justify-between gap-3">
            <div>
              <p class="font-extrabold">{{ u.name }}</p>
              <p class="text-white/60 text-sm">{{ u.email }}</p>
            </div>

            <div class="flex items-center gap-2">
              <select v-model="u.role" class="input">
                <option>user</option>
                <option>instructor</option>
                <option>admin</option>
              </select>
              <button class="btn" @click="saveRole(u)">Save</button>
            </div>
          </div>
        </div>
      </div>

      <p v-if="error" class="text-red-300 mt-4">{{ error }}</p>
    </div>
  </div>
</template>

<script setup lang="ts">
definePageMeta({ middleware: ['admin'] })
const { request } = useApi()
const users = ref<any[]>([])
const error = ref('')

onMounted(async () => {
  try {
    users.value = await request('/admin/users', { method: 'GET' })
  } catch (e:any) {
    error.value = e?.data?.detail || e?.message || 'Load failed'
  }
})

const saveRole = async (u: any) => {
  await request(`/admin/users/${u.id}/role`, { method: 'PATCH', body: { role: u.role } })
}
</script>

<style scoped>
.card{ @apply rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl p-5; }
.input{ @apply rounded-xl px-3 py-2 bg-black/30 border border-white/10; }
.btn{ @apply rounded-xl px-4 py-2 font-extrabold bg-white/10 hover:bg-white/15; }
</style>
