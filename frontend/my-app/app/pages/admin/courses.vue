<template>
  <div class="min-h-screen bg-black text-white px-6 py-10">
    <div class="max-w-6xl mx-auto">
      <h1 class="text-3xl font-extrabold">Courses</h1>

      <div class="mt-6 space-y-3">
        <div
          v-for="c in courses"
          :key="c.id"
          class="rounded-2xl border border-white/10 bg-white/[0.06] backdrop-blur-xl p-5"
        >
          <div class="flex items-center justify-between gap-4">
            <div>
              <p class="font-extrabold">{{ c.title }}</p>
              <p class="text-white/60 text-sm">
                ฿{{ Number(c.price).toLocaleString() }} • {{ c.published ? 'Published' : 'Draft' }}
              </p>
            </div>

            <button
              class="rounded-xl px-4 py-2 font-extrabold bg-white/10 hover:bg-white/15 transition"
              @click="toggle(c)"
            >
              {{ c.published ? 'Unpublish' : 'Publish' }}
            </button>
          </div>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup lang="ts">
definePageMeta({ middleware: ['admin'] })

const { request } = useApi()
const courses = ref<any[]>([])

onMounted(async () => {
  courses.value = await request('/admin/courses', { method: 'GET' })
})

const toggle = async (c: any) => {
  const next = !c.published
  await request(`/admin/courses/${c.id}/publish`, {
    method: 'PATCH',
    body: { published: next }
  })
  c.published = next
}
</script>
