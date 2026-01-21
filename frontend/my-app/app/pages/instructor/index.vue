<script setup lang="ts">
definePageMeta({ layout: 'instructor', middleware: ['instructor'] })

const { request } = useApi()

const loading = ref(true)
const error = ref<string | null>(null)
const courses = ref<any[]>([])

const fetchMyCourses = async () => {
  loading.value = true
  error.value = null
  try {
    const res = await request('/instructor/courses', { method: 'GET' })
    courses.value = Array.isArray(res) ? res : []
  } catch (e: any) {
    error.value = e?.data?.detail || e?.message || 'โหลดข้อมูลไม่สำเร็จ'
  } finally {
    loading.value = false
  }
}

onMounted(fetchMyCourses)

const totalCourses = computed(() => courses.value.length)
const totalLessons = computed(() =>
  courses.value.reduce((sum, c) => sum + (c.curriculum?.length || 0), 0)
)
</script>

<template>
  <div>
    <div class="flex items-end justify-between gap-4">
      <div>
        <h1 class="text-3xl font-extrabold">Instructor Dashboard</h1>
        <p class="text-white/60 mt-1">จัดการคอร์สของคุณ • เพิ่มบทเรียน • อัปโหลดวิดีโอ</p>
      </div>

      <NuxtLink
        to="/instructor/courses"
        class="rounded-2xl px-4 py-2 border border-white/10 bg-white/5 hover:bg-white/10 transition text-sm font-semibold"
      >
        Manage Courses →
      </NuxtLink>
    </div>

    <!-- Stats -->
    <div class="mt-6 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
      <div class="rounded-3xl border border-white/10 bg-white/5 p-5">
        <p class="text-white/60 text-sm">Courses</p>
        <p class="text-3xl font-extrabold mt-1">{{ totalCourses }}</p>
      </div>

      <div class="rounded-3xl border border-white/10 bg-white/5 p-5">
        <p class="text-white/60 text-sm">Lessons</p>
        <p class="text-3xl font-extrabold mt-1">{{ totalLessons }}</p>
      </div>

      <div class="rounded-3xl border border-white/10 bg-white/5 p-5">
        <p class="text-white/60 text-sm">Status</p>
        <p class="text-lg font-extrabold mt-1 text-pink-200">Instructor Verified</p>
      </div>
    </div>

    <div v-if="loading" class="mt-8 text-white/60">Loading...</div>

    <div
      v-else-if="error"
      class="mt-8 rounded-3xl border border-red-500/20 bg-red-500/10 p-5"
    >
      <p class="font-extrabold">โหลดไม่สำเร็จ</p>
      <p class="text-white/70 text-sm mt-1">{{ error }}</p>
    </div>

    <!-- Recent courses -->
    <div v-else class="mt-8">
      <h2 class="text-lg font-extrabold mb-4">Your Courses</h2>

      <div v-if="courses.length === 0" class="rounded-3xl border border-white/10 bg-white/5 p-6">
        <p class="font-extrabold">คุณยังไม่มีคอร์ส</p>
        <p class="text-white/60 text-sm mt-1">ไปสร้างคอร์สแรกของคุณได้เลย</p>

        <NuxtLink
          to="/instructor/courses/new"
          class="inline-flex mt-4 rounded-2xl px-4 py-2 bg-pink-500/90 hover:bg-pink-500 transition text-sm font-extrabold"
        >
          + Create Course
        </NuxtLink>
      </div>

      <div v-else class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <NuxtLink
          v-for="c in courses.slice(0, 4)"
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
  </div>
</template>
