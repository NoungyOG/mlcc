<template>
  <div class="min-h-screen bg-black text-white">
    <!-- Background glow -->
    <div class="pointer-events-none fixed inset-0 overflow-hidden">
      <div class="absolute -top-40 -left-40 h-[520px] w-[520px] rounded-full bg-pink-500/25 blur-3xl"></div>
      <div class="absolute -bottom-40 -right-40 h-[520px] w-[520px] rounded-full bg-purple-500/20 blur-3xl"></div>
      <div class="absolute left-1/2 top-1/2 h-[720px] w-[720px] -translate-x-1/2 -translate-y-1/2 rounded-full bg-cyan-500/10 blur-3xl"></div>
      <div class="absolute inset-0 opacity-[0.05] noise"></div>
    </div>

    <div class="relative max-w-7xl mx-auto px-6 py-8">
      <!-- Loading -->
      <div v-if="!course" class="text-white/60 py-10 animate-pulse">Loading...</div>

      <div v-else>
        <!-- Header -->
        <div class="flex flex-col gap-4 md:flex-row md:items-end md:justify-between">
          <div class="min-w-0">
            <p class="text-white/60 text-sm">Course Player</p>

            <h1 class="text-2xl md:text-3xl font-extrabold tracking-tight truncate">
              {{ course.title }}
            </h1>

            <!-- ✅ pills aligned -->
            <div class="mt-2 flex flex-wrap items-center gap-x-2 gap-y-2">
              <span class="pill pill-soft">
                {{ course.curriculum?.length || 0 }} lessons
              </span>

              <span v-if="current" class="pill pill-pink truncate max-w-[320px] md:max-w-[420px]">
                Now: <span class="ml-1 font-semibold">{{ current.title }}</span>
              </span>

              <span class="pill pill-dark">
                {{ prettyCurrentTime }} / {{ prettyDuration }}
              </span>

              <span v-if="pendingSeek != null" class="pill pill-dark">
                Jump: {{ secToPretty(pendingSeek) }}
              </span>
            </div>
          </div>

          <!-- Progress card -->
          <div class="w-full md:w-[380px] rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl p-4">
            <div class="flex items-center justify-between text-sm">
              <p class="text-white/70 font-semibold">Progress</p>
              <p class="text-white/60">{{ progressPct }}%</p>
            </div>

            <div class="mt-3 h-2 rounded-full bg-white/10 overflow-hidden">
              <div
                class="h-full rounded-full bg-gradient-to-r from-pink-400 to-purple-400"
                :style="{ width: progressPct + '%' }"
              />
            </div>

            <!-- ✅ buttons aligned -->
            <div class="mt-3 grid grid-cols-3 gap-2">
              <button
                class="btn btn-ghost"
                @click="markCompleted()"
                :disabled="!current?.id"
              >
                ✓ Done
              </button>

              <button
                class="btn btn-ghost"
                @click="resume()"
                :disabled="pendingSeek == null || !videoEl"
                title="Resume ไปยังเวลาที่มากับ query"
              >
                Resume
              </button>

              <button
                class="btn btn-ghost"
                @click="copyShareLink()"
                title="คัดลอกลิงก์บท/เวลา"
              >
                Share
              </button>
            </div>

            <p class="text-xs text-white/45 mt-2 leading-relaxed">
              *UI mock: แชร์ลิงก์จะสร้าง <span class="text-white/60">?lesson=...&t=...</span>
            </p>
          </div>
        </div>

        <!-- Main -->
        <div class="mt-6 grid grid-cols-1 lg:grid-cols-12 gap-6">
          <!-- Player -->
          <div class="lg:col-span-8">
            <div class="rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl overflow-hidden">
              <!-- Video -->
              <div class="relative">
                <video
                  ref="videoEl"
                  v-if="current?.videoUrl"
                  :src="current.videoUrl"
                  controls
                  class="w-full aspect-video bg-black"
                  @loadedmetadata="onLoadedMeta"
                  @timeupdate="onTimeUpdate"
                />
                <div v-else class="p-10 text-white/60">เลือกบทเรียนเพื่อเริ่มดู</div>

                <!-- loading overlay -->
                <div
                  v-if="current?.videoUrl && !videoReady"
                  class="absolute inset-0 flex items-center justify-center bg-black/50"
                >
                  <div class="pill pill-dark">Loading video...</div>
                </div>

                <!-- Top overlay bar -->
                <div class="absolute left-4 right-4 top-4 flex items-center justify-between gap-3">
                  <div class="pill pill-dark gap-2">
                    <span class="h-2 w-2 rounded-full bg-pink-400 animate-pulse"></span>
                    <p class="text-xs font-semibold text-white/80 leading-none">Now Playing</p>
                  </div>

                  <div class="inline-flex items-center gap-2">
                    <button class="btn btn-top" :disabled="!hasPrev" @click="goPrev()">← Prev</button>
                    <button class="btn btn-top" :disabled="!hasNext" @click="goNext()">Next →</button>
                  </div>
                </div>

                <!-- Bottom overlay: lesson progress -->
                <div class="absolute left-0 right-0 bottom-0 p-4">
                  <div class="rounded-2xl border border-white/10 bg-black/45 backdrop-blur-xl px-4 py-3">
                    <div class="flex items-center justify-between text-xs text-white/70 leading-none">
                      <span>Lesson progress</span>
                      <span>{{ lessonPct }}%</span>
                    </div>
                    <div class="mt-2 h-2 rounded-full bg-white/10 overflow-hidden">
                      <div
                        class="h-full rounded-full bg-gradient-to-r from-pink-400/90 to-purple-400/90"
                        :style="{ width: lessonPct + '%' }"
                      />
                    </div>
                  </div>
                </div>
              </div>

              <!-- Lesson meta -->
              <div class="p-5">
                <div class="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
                  <div class="min-w-0">
                    <p class="text-white/60 text-sm">Lesson</p>
                    <p class="text-lg font-extrabold truncate">
                      {{ current?.title || '—' }}
                    </p>
                    <p class="text-white/50 text-sm leading-none">
                      <span>{{ current?.time || '' }}</span>
                      <span class="mx-2 text-white/20">•</span>
                      <span class="text-white/60">{{ prettyCurrentTime }} / {{ prettyDuration }}</span>
                    </p>
                  </div>

                  <!-- ✅ actions aligned -->
                  <div class="grid grid-cols-3 gap-2 w-full md:w-auto md:inline-grid md:auto-cols-max md:grid-flow-col">
                    <button class="btn btn-ghost" @click="toggleTheater()">Theater</button>
                    <button class="btn btn-ghost" @click="downloadAssets()">Download</button>
                    <button class="btn btn-pink" @click="reportIssue()">Report</button>
                  </div>
                </div>

                <!-- Notes (UI) -->
                <div class="mt-4 rounded-2xl border border-white/10 bg-black/20 p-4">
                  <div class="flex items-start justify-between gap-3">
                    <div>
                      <p class="text-sm font-semibold text-white/80">Notes</p>
                      <p class="text-sm text-white/55 mt-1 leading-relaxed">
                        เพิ่มโน้ต/สรุปบทเรียนตรงนี้ได้ (ทำเป็นระบบบันทึกภายหลัง)
                      </p>
                    </div>

                    <span
                      v-if="current?.id && completedIds.has(current.id)"
                      class="pill pill-xs pill-green"
                    >
                      Completed
                    </span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Sidebar -->
          <div class="lg:col-span-4">
            <!-- ✅ use grid for consistent spacing -->
            <div class="lg:sticky lg:top-6 grid gap-4">
              <!-- Search -->
              <div class="rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl p-5">
                <div class="flex items-center justify-between">
                  <p class="font-extrabold">Lessons</p>
                  <span class="text-xs text-white/50">⌘K</span>
                </div>

                <div class="relative mt-3">
                  <input
                    v-model="q"
                    placeholder="ค้นหาบทเรียน..."
                    class="w-full h-11 rounded-2xl border border-white/10 bg-black/30 px-4 text-sm
                           placeholder:text-white/35 outline-none focus:border-pink-400/40"
                  />
                  <span class="absolute right-4 top-1/2 -translate-y-1/2 text-white/35">🔎</span>
                </div>

                <div class="mt-4 max-h-[520px] overflow-auto pr-1">
                  <button
                    v-for="(l, idx) in filteredLessons"
                    :key="l.id"
                    @click="selectLesson(l)"
                    class="w-full text-left rounded-2xl px-4 py-3 border transition mb-2"
                    :class="isActive(l)
                      ? 'border-pink-400/40 bg-pink-500/10 shadow-[0_0_0_1px_rgba(236,72,153,0.15)]'
                      : 'border-white/10 bg-black/20 hover:bg-white/5'"
                  >
                    <div class="flex items-start gap-3">
                      <div
                        class="mt-0.5 h-8 w-8 rounded-xl flex items-center justify-center text-xs font-extrabold
                               border border-white/10 leading-none"
                        :class="isActive(l) ? 'bg-pink-500/20 text-pink-200' : 'bg-white/5 text-white/60'"
                      >
                        {{ String(idx + 1).padStart(2, '0') }}
                      </div>

                      <div class="min-w-0 flex-1">
                        <p class="font-semibold truncate leading-snug">{{ l.title }}</p>
                        <p class="text-xs text-white/55 mt-1 leading-none">
                          {{ l.time }}
                          <span class="mx-2 text-white/20">•</span>
                          <span class="text-white/45">ID: {{ l.id }}</span>
                        </p>

                        <div v-if="completedIds.has(l.id)" class="mt-2">
                          <span class="pill pill-xs pill-green">Completed</span>
                        </div>
                      </div>

                      <div class="shrink-0 flex items-center">
                        <span
                          class="pill pill-xs"
                          :class="isActive(l) ? 'pill-pink' : 'pill-dark'"
                        >
                          {{ isActive(l) ? 'Playing' : 'Watch' }}
                        </span>
                      </div>
                    </div>
                  </button>

                  <p v-if="filteredLessons.length === 0" class="text-white/60 text-sm py-6 text-center">
                    ไม่พบบทเรียนที่ค้นหา
                  </p>
                </div>
              </div>

              <!-- Mini actions -->
              <div class="rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl p-5">
                <p class="font-extrabold">Quick Actions</p>
                <div class="mt-3 grid grid-cols-2 gap-2">
                  <button class="btn btn-ghost h-11">Quiz (UI)</button>
                  <button class="btn btn-ghost h-11">Certificate (UI)</button>
                </div>
                <p class="text-xs text-white/45 mt-3 leading-relaxed">
                  *ปุ่มพวกนี้เป็น UI ก่อน เดี๋ยวค่อยผูก API จริง
                </p>
              </div>
            </div>
          </div>
        </div>

        <!-- toast -->
        <div
          v-if="toast"
          class="fixed bottom-6 left-1/2 -translate-x-1/2 z-50
                 rounded-2xl border border-white/10 bg-black/60 backdrop-blur-xl
                 px-4 py-2 text-sm text-white/80 shadow-lg"
        >
          {{ toast }}
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
definePageMeta({ middleware: [] })

const route = useRoute()
const id = String(route.params.id)

const course = ref<any>(null)
const current = ref<any>(null)

const myCourses = [
  {
    id: 'English for Communication',
    title: 'English for Communication',
    curriculum: [
      { id: 'l1', title: 'Airport Basics', time: '06:30', videoUrl: '/videos/airport.mp4' },
      { id: 'l2', title: 'Hotel Check-in', time: '08:10', videoUrl: '/videos/hotel.mp4' },
      { id: 'l3', title: 'Asking for Directions', time: '07:40', videoUrl: '/videos/directions.mp4' }
    ]
  },
  {
    id: 'english-interview',
    title: 'English for Job Interviews',
    curriculum: [
      { id: 'l1', title: 'Tell me about yourself', time: '09:20', videoUrl: '/videos/interview1.mp4' },
      { id: 'l2', title: 'Strengths & Weaknesses', time: '10:05', videoUrl: '/videos/interview2.mp4' }
    ]
  }
]

const videoEl = ref<HTMLVideoElement | null>(null)
const videoReady = ref(false)
const pendingSeek = ref<number | null>(null)
const currentTime = ref(0)
const duration = ref(0)

// UI state
const q = ref('')
const completedIds = ref<Set<string>>(new Set())

const toast = ref<string | null>(null)
function showToast(msg: string) {
  toast.value = msg
  window.clearTimeout((showToast as any)._t)
  ;(showToast as any)._t = window.setTimeout(() => (toast.value = null), 1600)
}

const filteredLessons = computed(() => {
  const list = course.value?.curriculum || []
  const s = q.value.trim().toLowerCase()
  if (!s) return list
  return list.filter((l: any) => String(l.title || '').toLowerCase().includes(s))
})

const currentIndex = computed(() => {
  const list = course.value?.curriculum || []
  return list.findIndex((l: any) => l?.id === current.value?.id)
})

const hasPrev = computed(() => currentIndex.value > 0)
const hasNext = computed(() => {
  const list = course.value?.curriculum || []
  return currentIndex.value >= 0 && currentIndex.value < list.length - 1
})

const progressPct = computed(() => {
  const list = course.value?.curriculum || []
  const total = list.length || 0
  if (!total) return 0
  const done = completedIds.value.size
  const inProgressBonus = current.value?.id && !completedIds.value.has(current.value.id) ? 0.1 : 0
  return Math.min(100, Math.round(((done + inProgressBonus) / total) * 100))
})

function mmssToSec(mmss?: string) {
  if (!mmss) return 0
  const [mm, ss] = mmss.split(':').map(n => Number(n))
  if (!Number.isFinite(mm) || !Number.isFinite(ss)) return 0
  return Math.max(0, mm * 60 + ss)
}

const lessonPct = computed(() => {
  const d = duration.value || mmssToSec(current.value?.time)
  if (!d) return 0
  return Math.min(100, Math.round((currentTime.value / d) * 100))
})

const prettyCurrentTime = computed(() => secToPretty(currentTime.value))
const prettyDuration = computed(() => {
  const d = duration.value || mmssToSec(current.value?.time)
  return secToPretty(d)
})

function isActive(l: any) {
  return l?.id === current.value?.id
}

function secToPretty(sec: number) {
  const s = Math.max(0, Math.floor(sec || 0))
  const mm = String(Math.floor(s / 60)).padStart(2, '0')
  const ss = String(s % 60).padStart(2, '0')
  return `${mm}:${ss}`
}

function parseSeekSec() {
  const raw = route.query.t
  const sec = Number(raw)
  if (!Number.isFinite(sec) || sec < 0) return 0
  return Math.floor(sec)
}

function onLoadedMeta() {
  if (!videoEl.value) return
  videoReady.value = true
  duration.value = Number.isFinite(videoEl.value.duration) ? videoEl.value.duration : 0

  if (pendingSeek.value == null) return

  const dur = videoEl.value.duration
  const target =
    Number.isFinite(dur) && dur > 0
      ? Math.min(pendingSeek.value, Math.max(0, dur - 0.5))
      : pendingSeek.value

  videoEl.value.currentTime = target
  currentTime.value = target
  pendingSeek.value = null
}

function onTimeUpdate() {
  if (!videoEl.value) return
  currentTime.value = videoEl.value.currentTime || 0
  duration.value = Number.isFinite(videoEl.value.duration) ? videoEl.value.duration : duration.value
}

function selectLesson(l: any) {
  current.value = l
  pendingSeek.value = null
  currentTime.value = 0
  duration.value = 0
  videoReady.value = false
}

function goPrev() {
  const list = course.value?.curriculum || []
  const idx = currentIndex.value
  if (idx > 0) selectLesson(list[idx - 1])
}

function goNext() {
  const list = course.value?.curriculum || []
  const idx = currentIndex.value
  if (idx >= 0 && idx < list.length - 1) selectLesson(list[idx + 1])
}

function markCompleted() {
  if (!current.value?.id) return
  completedIds.value.add(current.value.id)
  showToast('Marked as completed')
}

function resume() {
  if (!videoEl.value) return
  const t = parseSeekSec()
  pendingSeek.value = t
  nextTick(() => onLoadedMeta())
  showToast(`Resume to ${secToPretty(t)}`)
}

async function copyShareLink() {
  if (!course.value) return
  const lessonId = current.value?.id || course.value.curriculum?.[0]?.id
  const t = Math.floor(currentTime.value || 0)

  const path = route.path
  const url = `${window.location.origin}${path}?lesson=${encodeURIComponent(lessonId)}&t=${encodeURIComponent(String(t))}`

  try {
    await navigator.clipboard.writeText(url)
    showToast('Copied share link!')
  } catch {
    showToast('Copy failed')
  }
}

function toggleTheater() {
  showToast('Theater (UI)')
}

function downloadAssets() {
  showToast('Download (UI)')
}

function reportIssue() {
  showToast('Report (UI)')
}

onMounted(() => {
  course.value = myCourses.find((c) => String(c.id) === id) || null
  if (!course.value) return

  const lessonId = String(route.query.lesson || '')
  const found = course.value.curriculum?.find((l: any) => l.id === lessonId) || null
  current.value = found || course.value?.curriculum?.[0] || null

  pendingSeek.value = parseSeekSec()
})

watch(
  () => [route.query.lesson, route.query.t],
  async () => {
    if (!course.value) return

    const lessonId = String(route.query.lesson || '')
    const found = course.value.curriculum?.find((l: any) => l.id === lessonId) || null
    if (found) selectLesson(found)

    pendingSeek.value = parseSeekSec()
    await nextTick()
    onLoadedMeta()
  }
)
</script>

<style scoped>
.noise {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='140' height='140' filter='url(%23n)' opacity='.35'/%3E%3C/svg%3E");
}

/* ✅ alignment helpers (pill/button) */
.pill {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 28px;
  padding: 0 10px;
  border-radius: 9999px;
  border: 1px solid rgba(255, 255, 255, 0.10);
  background: rgba(255, 255, 255, 0.06);
  font-size: 12px;
  line-height: 1;
  white-space: nowrap;
}

.pill-xs {
  height: 24px;
  padding: 0 8px;
  font-size: 11px;
}

.pill-soft {
  background: rgba(255, 255, 255, 0.06);
}

.pill-dark {
  background: rgba(0, 0, 0, 0.25);
}

.pill-pink {
  border-color: rgba(236, 72, 153, 0.25);
  background: rgba(236, 72, 153, 0.12);
  color: rgba(253, 232, 255, 0.95);
}

.pill-green {
  border-color: rgba(52, 211, 153, 0.25);
  background: rgba(16, 185, 129, 0.12);
  color: rgba(209, 250, 229, 0.95);
}

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 40px; /* ✅ all buttons same height */
  padding: 0 12px;
  border-radius: 16px;
  font-size: 14px;
  line-height: 1;
  font-weight: 700;
  transition: 150ms ease;
  border: 1px solid rgba(255, 255, 255, 0.10);
}

.btn-ghost {
  background: rgba(0, 0, 0, 0.30);
}
.btn-ghost:hover {
  background: rgba(255, 255, 255, 0.06);
}

.btn-top {
  height: 36px;
  font-weight: 700;
  background: rgba(0, 0, 0, 0.40);
}
.btn-top:hover {
  background: rgba(255, 255, 255, 0.10);
}

.btn-pink {
  height: 40px;
  border-color: rgba(236, 72, 153, 0.25);
  background: rgba(236, 72, 153, 0.15);
}
.btn-pink:hover {
  background: rgba(236, 72, 153, 0.25);
}
.btn:disabled {
  opacity: 0.45;
  cursor: not-allowed;
}
</style>
