<script setup lang="ts">
definePageMeta({ layout: 'instructor', middleware: ['instructor'] })

const { request } = useApi()

const loading = ref(true)
const error = ref<string | null>(null)
const courses = ref<any[]>([])

const fetchCourses = async () => {
  loading.value = true
  error.value = null
  try {
    const res = await request('/instructor/courses', { method: 'GET' })
    courses.value = Array.isArray(res) ? res : []
  } catch (e: any) {
    error.value = e?.data?.detail || e?.message || 'โหลดไม่สำเร็จ'
  } finally {
    loading.value = false
  }
}

onMounted(fetchCourses)
</script>

<template>
  <div>
    <div class="flex items-end justify-between gap-4">
      <div>
        <h1 class="text-2xl font-extrabold">My Courses</h1>
        <p class="text-white/60 mt-1">คอร์สที่คุณเป็นเจ้าของ (Instructor)</p>
      </div>

      <NuxtLink
        to="/instructor/courses/new"
        class="rounded-2xl px-4 py-2 bg-pink-500/90 hover:bg-pink-500 transition text-sm font-extrabold"
      >
        + Create Course
      </NuxtLink>
    </div>

    <div v-if="loading" class="mt-6 text-white/60">Loading...</div>

    <div v-else-if="error" class="mt-6 rounded-3xl border border-red-500/20 bg-red-500/10 p-5">
      <p class="font-extrabold">โหลดข้อมูลไม่สำเร็จ</p>
      <p class="text-white/70 text-sm mt-1">{{ error }}</p>
    </div>

    <div v-else class="mt-6 grid grid-cols-1 md:grid-cols-2 gap-4">
      <NuxtLink
        v-for="c in courses"
        :key="c.id"
        :to="`/instructor/courses/${c.id}`"
        class="rounded-3xl border border-white/10 bg-white/5 p-5 hover:bg-white/10 transition"
      >
        <p class="font-extrabold text-lg truncate">{{ c.title }}</p>
        <p class="text-white/60 text-sm mt-1 line-clamp-2">{{ c.description }}</p>

        <div class="mt-4 flex items-center justify-between text-xs text-white/50">
          <span>Lessons: {{ c.curriculum?.length || 0 }}</span>
          <span>฿{{ c.price || 0 }}</span>
        </div>
      </NuxtLink>
    </div>
  </div>
</template>
