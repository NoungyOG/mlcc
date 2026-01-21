<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'

type Lesson = {
  id: string
  title: string
  durationMin: number
  videoUrl: string
  downloads?: { name: string; url: string }[]
  quiz?: {
    questions: { q: string; choices: string[]; answerIndex: number }[]
  }
}

type Course = {
  id: string
  title: string
  instructor: string
  lessons: Lesson[]
}

/** --------- MOCK: สมมติว่า orderId นี้ซื้อคอร์สนี้แล้ว --------- */
function mockFetchPurchasedCourse(orderId: string): { course: Course; studentName: string } | null {
  // TODO: ทีหลังค่อยเปลี่ยนเป็น call backend: GET /orders/:orderId/learning
  const course: Course = {
    id: 'english-001',
    title: 'English for Career Starter',
    instructor: 'Teacher May',
    lessons: [
      {
        id: 'l1',
        title: 'Introduction + 목표การเรียน',
        durationMin: 8,
        videoUrl: 'https://www.w3schools.com/html/mov_bbb.mp4',
        downloads: [{ name: 'Slide.pdf', url: 'https://example.com/slide.pdf' }],
        quiz: {
          questions: [
            { q: 'Career English เน้นอะไร?', choices: ['Grammar อย่างเดียว', 'สื่อสารในงานจริง', 'แปลภาษาเท่านั้น'], answerIndex: 1 }
          ]
        }
      },
      {
        id: 'l2',
        title: 'Job Interview Basics',
        durationMin: 14,
        videoUrl: 'https://www.w3schools.com/html/movie.mp4',
        downloads: [{ name: 'Interview-Checklist.pdf', url: 'https://example.com/checklist.pdf' }]
      },
      {
        id: 'l3',
        title: 'Email & Workplace Phrases',
        durationMin: 12,
        videoUrl: 'https://www.w3schools.com/html/mov_bbb.mp4',
        quiz: {
          questions: [
            { q: 'คำลงท้าย email ที่สุภาพ?', choices: ['Yo', 'Best regards', 'LOL'], answerIndex: 1 }
          ]
        }
      }
    ]
  }

  // สมมติว่าถ้ารูปแบบ orderId มีค่า ก็ผ่าน
  if (!orderId) return null
  return { course, studentName: 'Natthanon' }
}

/** ----------------- State ----------------- */
const route = useRoute()
const router = useRouter()
const orderId = String(route.params.orderId || '')

const data = ref<{ course: Course; studentName: string } | null>(null)

const activeLessonId = ref<string>('')
const completed = ref<Record<string, boolean>>({}) // lessonId -> true/false
const quizScore = ref<Record<string, number>>({}) // lessonId -> score
const resumeTime = ref<Record<string, number>>({}) // lessonId -> seconds

const showQuiz = ref(false)
const quizLessonId = ref<string>('')

/** ----------------- Persist keys ----------------- */
const storageKey = (suffix: string) => `lernC:learn:${orderId}:${suffix}`

function loadProgress() {
  try {
    completed.value = JSON.parse(localStorage.getItem(storageKey('completed')) || '{}')
    quizScore.value = JSON.parse(localStorage.getItem(storageKey('quizScore')) || '{}')
    resumeTime.value = JSON.parse(localStorage.getItem(storageKey('resumeTime')) || '{}')
    activeLessonId.value = localStorage.getItem(storageKey('activeLessonId')) || ''
  } catch {
    // ignore
  }
}

function saveProgress() {
  localStorage.setItem(storageKey('completed'), JSON.stringify(completed.value))
  localStorage.setItem(storageKey('quizScore'), JSON.stringify(quizScore.value))
  localStorage.setItem(storageKey('resumeTime'), JSON.stringify(resumeTime.value))
  localStorage.setItem(storageKey('activeLessonId'), activeLessonId.value)
}

/** ----------------- Derived ----------------- */
const course = computed(() => data.value?.course)
const studentName = computed(() => data.value?.studentName || '')

const lessons = computed(() => course.value?.lessons || [])
const activeLesson = computed(() => lessons.value.find(l => l.id === activeLessonId.value) || lessons.value[0])

const progressPct = computed(() => {
  const total = lessons.value.length || 1
  const done = lessons.value.filter(l => completed.value[l.id]).length
  return Math.round((done / total) * 100)
})

const isAllCompleted = computed(() => lessons.value.length > 0 && lessons.value.every(l => completed.value[l.id]))

/** ----------------- Actions ----------------- */
function selectLesson(id: string) {
  activeLessonId.value = id
  saveProgress()
}

function toggleCompleted(id: string) {
  completed.value[id] = !completed.value[id]
  saveProgress()
}

function openQuiz(lessonId: string) {
  quizLessonId.value = lessonId
  showQuiz.value = true
}

function onQuizFinish(scorePercent: number) {
  quizScore.value[quizLessonId.value] = scorePercent
  showQuiz.value = false
  saveProgress()
}

function goCertificate() {
  router.push(`/certificate/${orderId}`)
}

/** ----------------- Init ----------------- */
onMounted(() => {
  data.value = mockFetchPurchasedCourse(orderId)

  if (!data.value) {
    // ถ้า orderId ไม่ถูกต้อง / ไม่ได้ซื้อ
    router.replace('/my-courses')
    return
  }

  loadProgress()

  if (!activeLessonId.value && lessons.value[0]) {
    activeLessonId.value = lessons.value[0].id
  }
  saveProgress()
})

watch([completed, quizScore, resumeTime, activeLessonId], saveProgress, { deep: true })
</script>

<template>
  <div class="min-h-screen bg-black text-white">
    <div class="max-w-7xl mx-auto px-6 py-8">
      <!-- Top bar -->
      <div class="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
        <div>
          <h1 class="text-2xl font-extrabold">เรียนคอร์ส: {{ course?.title }}</h1>
          <p class="text-white/60 text-sm">ผู้สอน: {{ course?.instructor }} • ผู้เรียน: {{ studentName }}</p>
        </div>

        <div class="flex items-center gap-3">
          <div class="w-44">
            <div class="text-xs text-white/60 mb-1">Progress: {{ progressPct }}%</div>
            <div class="h-2 rounded-full bg-white/10 overflow-hidden">
              <div class="h-full bg-pink-500" :style="{ width: progressPct + '%' }" />
            </div>
          </div>

          <button
            class="rounded-xl px-4 py-2 bg-white/10 hover:bg-white/15 border border-white/10"
            @click="router.push('/my-courses')"
          >
            ← My Courses
          </button>

          <button
            class="rounded-xl px-4 py-2 bg-pink-500 hover:bg-pink-600 text-black font-extrabold disabled:opacity-40"
            :disabled="!isAllCompleted"
            @click="goCertificate"
            title="ต้องเรียนครบทุกบทก่อน"
          >
            Certificate
          </button>
        </div>
      </div>

      <!-- Layout -->
      <div class="mt-6 grid grid-cols-1 lg:grid-cols-[1fr_360px] gap-6">
        <!-- Player -->
        <div class="rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl overflow-hidden">
          <div class="p-5 border-b border-white/10">
            <div class="flex items-start justify-between gap-4">
              <div>
                <h2 class="text-lg font-extrabold">{{ activeLesson?.title }}</h2>
                <p class="text-white/60 text-sm">
                  ระยะเวลาโดยประมาณ: {{ activeLesson?.durationMin }} นาที
                  <span v-if="quizScore[activeLesson?.id || ''] != null" class="ml-2">
                    • Quiz: {{ quizScore[activeLesson?.id || ''] }}%
                  </span>
                </p>
              </div>

              <button
                class="rounded-2xl px-4 py-2 border border-white/10 bg-white/10 hover:bg-white/15"
                @click="toggleCompleted(activeLesson?.id || '')"
              >
                <span v-if="completed[activeLesson?.id || '']">✅ Completed</span>
                <span v-else>⬜ Mark as completed</span>
              </button>
            </div>
          </div>

          <div class="p-5">
            <!-- Video -->
            <video
              v-if="activeLesson?.videoUrl"
              class="w-full rounded-2xl border border-white/10 bg-black"
              controls
              playsinline
              :src="activeLesson.videoUrl"
              @timeupdate="(e:any) => {
                const t = e?.target?.currentTime || 0
                resumeTime[activeLesson?.id || ''] = t
              }"
              @loadedmetadata="(e:any) => {
                const id = activeLesson?.id || ''
                const t = resumeTime[id] || 0
                if (t > 1) e.target.currentTime = t
              }"
            />

            <!-- Downloads + Quiz -->
            <div class="mt-5 grid grid-cols-1 md:grid-cols-2 gap-4">
              <div class="rounded-2xl border border-white/10 bg-white/5 p-4">
                <div class="font-extrabold mb-2">ไฟล์ประกอบ</div>
                <div v-if="activeLesson?.downloads?.length" class="space-y-2">
                  <a
                    v-for="f in activeLesson.downloads"
                    :key="f.name"
                    :href="f.url"
                    target="_blank"
                    class="block rounded-xl px-3 py-2 bg-white/10 hover:bg-white/15 border border-white/10"
                  >
                    ⬇️ {{ f.name }}
                  </a>
                </div>
                <div v-else class="text-white/60 text-sm">ไม่มีไฟล์ประกอบในบทนี้</div>
              </div>

              <div class="rounded-2xl border border-white/10 bg-white/5 p-4">
                <div class="font-extrabold mb-2">แบบฝึกหัด / Quiz</div>
                <div v-if="activeLesson?.quiz?.questions?.length">
                  <button
                    class="w-full rounded-xl px-3 py-2 bg-pink-500 hover:bg-pink-600 text-black font-extrabold"
                    @click="openQuiz(activeLesson.id)"
                  >
                    ทำ Quiz ตอนนี้
                  </button>
                  <p class="text-white/60 text-sm mt-2">
                    คะแนนจะถูกบันทึกอัตโนมัติ
                  </p>
                </div>
                <div v-else class="text-white/60 text-sm">บทนี้ยังไม่มี Quiz</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Sidebar lessons -->
        <aside class="rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl overflow-hidden">
          <div class="p-5 border-b border-white/10">
            <h3 class="font-extrabold">รายการบทเรียน</h3>
            <p class="text-white/60 text-sm">{{ lessons.length }} บท</p>
          </div>

          <div class="p-3 space-y-2 max-h-[70vh] overflow-auto">
            <button
              v-for="(l, idx) in lessons"
              :key="l.id"
              class="w-full text-left rounded-2xl p-3 border transition
                     hover:bg-white/10"
              :class="l.id === activeLessonId
                ? 'bg-white/10 border-pink-500/60'
                : 'bg-white/5 border-white/10'"
              @click="selectLesson(l.id)"
            >
              <div class="flex items-start justify-between gap-3">
                <div>
                  <div class="text-sm text-white/60">Lesson {{ idx + 1 }}</div>
                  <div class="font-extrabold leading-snug">{{ l.title }}</div>
                  <div class="text-xs text-white/60 mt-1">{{ l.durationMin }} นาที</div>
                </div>

                <div class="text-right text-xs">
                  <div v-if="completed[l.id]" class="text-green-400 font-extrabold">DONE</div>
                  <div v-else class="text-white/40">—</div>
                  <div v-if="quizScore[l.id] != null" class="mt-1 text-white/70">Quiz {{ quizScore[l.id] }}%</div>
                </div>
              </div>
            </button>
          </div>
        </aside>
      </div>
    </div>

    <!-- Quiz Modal (simple) -->
    <div v-if="showQuiz" class="fixed inset-0 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4 z-50">
      <div class="w-full max-w-2xl rounded-3xl border border-white/10 bg-[#0b0b0b] p-5">
        <div class="flex items-center justify-between">
          <h3 class="text-lg font-extrabold">Quiz</h3>
          <button class="px-3 py-2 rounded-xl bg-white/10 border border-white/10" @click="showQuiz=false">
            ✕
          </button>
        </div>

        <QuizBox
          v-if="course"
          :lesson="course.lessons.find(x => x.id === quizLessonId)!"
          @finish="onQuizFinish"
        />
      </div>
    </div>
  </div>
</template>

<!-- QuizBox component (inline for speed) -->
<script lang="ts">
import { defineComponent, ref, computed } from 'vue'

export default defineComponent({
  name: 'QuizBox',
  props: {
    lesson: { type: Object, required: true }
  },
  emits: ['finish'],
  setup(props, { emit }) {
    const qIndex = ref(0)
    const picked = ref<number | null>(null)
    const correctCount = ref(0)

    const questions = computed(() => (props.lesson as any)?.quiz?.questions || [])
    const current = computed(() => questions.value[qIndex.value])

    function submit() {
      if (picked.value == null) return
      if (picked.value === current.value.answerIndex) correctCount.value++

      picked.value = null
      if (qIndex.value < questions.value.length - 1) qIndex.value++
      else {
        const score = Math.round((correctCount.value / Math.max(1, questions.value.length)) * 100)
        emit('finish', score)
      }
    }

    return { qIndex, picked, correctCount, questions, current, submit }
  },
  template: `
    <div class="mt-4" v-if="questions.length">
      <div class="text-white/60 text-sm mb-2">ข้อ {{ qIndex+1 }} / {{ questions.length }}</div>
      <div class="font-extrabold text-base mb-3">{{ current.q }}</div>

      <div class="space-y-2">
        <button
          v-for="(c, i) in current.choices"
          :key="i"
          @click="picked = i"
          class="w-full text-left rounded-2xl p-3 border transition hover:bg-white/10"
          :class="picked===i ? 'bg-white/10 border-pink-500/60' : 'bg-white/5 border-white/10'"
        >
          {{ c }}
        </button>
      </div>

      <button
        class="mt-4 w-full rounded-2xl px-4 py-3 bg-pink-500 hover:bg-pink-600 text-black font-extrabold disabled:opacity-40"
        :disabled="picked==null"
        @click="submit"
      >
        ส่งคำตอบ
      </button>
    </div>

    <div v-else class="mt-4 text-white/60 text-sm">
      บทนี้ไม่มีคำถาม
    </div>
  `
})
</script>
