<template>
  <div class="min-h-screen bg-black text-white px-6 py-10">
    <!-- Background glow -->
    <div class="pointer-events-none fixed inset-0 overflow-hidden">
      <div class="absolute -top-40 -left-40 h-[520px] w-[520px] rounded-full bg-pink-500/25 blur-3xl"></div>
      <div class="absolute -bottom-40 -right-40 h-[520px] w-[520px] rounded-full bg-purple-500/20 blur-3xl"></div>
      <div class="absolute left-1/2 top-1/2 h-[720px] w-[720px] -translate-x-1/2 -translate-y-1/2 rounded-full bg-cyan-500/10 blur-3xl"></div>
    </div>

    <div class="relative max-w-6xl mx-auto">
      <div class="flex items-end justify-between gap-4">
        <div>
          <h1 class="text-3xl font-extrabold">My Courses</h1>
          <p class="text-white/60 mt-1">คอร์สที่คุณซื้อแล้วและสามารถเข้าเรียนได้</p>
        </div>

        <NuxtLink
          to="/courses"
          class="rounded-2xl px-4 py-2 border border-white/10 bg-white/[0.06] hover:bg-white/10 transition text-sm font-semibold"
        >
          Browse courses
        </NuxtLink>
      </div>

      <!-- Empty -->
      <div
        v-if="courses.length === 0"
        class="mt-8 rounded-3xl border border-white/10 bg-white/[0.06] p-6"
      >
        <p class="font-extrabold">ยังไม่มีคอร์สที่ซื้อ</p>
        <p class="text-white/60 text-sm mt-1">ไปเลือกคอร์สที่สนใจ แล้วกลับมาเริ่มเรียนได้เลย</p>

        <NuxtLink
          to="/courses"
          class="inline-flex mt-4 rounded-2xl px-4 py-2 bg-pink-500/90 hover:bg-pink-500 transition text-sm font-extrabold"
        >
          Go to courses
        </NuxtLink>
      </div>

      <!-- List -->
      <div v-else class="mt-6 grid grid-cols-1 md:grid-cols-2 gap-5">
        <div
          v-for="c in courses"
          :key="c.id"
          class="group rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl p-5 hover:bg-white/10 transition"
        >
          <!-- Top row -->
          <div class="flex gap-4">
            <img
              :src="c.image"
              class="h-20 w-28 rounded-2xl object-cover border border-white/10 bg-black/20"
              alt="course thumbnail"
              loading="lazy"
            />

            <div class="min-w-0 flex-1">
              <p class="font-extrabold truncate text-lg">{{ c.title }}</p>
              <p class="text-white/60 text-sm">{{ c.level || 'All levels' }}</p>

              <div class="mt-3 flex flex-wrap items-center gap-2">
                <span
                  class="text-[11px] rounded-full px-2 py-1 border border-white/10 bg-black/20 text-white/70"
                >
                  Lessons: {{ c.curriculum?.length || 0 }}
                </span>

                <span
                  v-if="resumeMeta(c).lesson"
                  class="text-[11px] rounded-full px-2 py-1 border border-pink-400/25 bg-pink-500/10 text-pink-100"
                >
                  กำลังเรียน
                </span>

                <span
                  v-if="resumeMeta(c).lastWatched"
                  class="text-[11px] rounded-full px-2 py-1 border border-white/10 bg-black/20 text-white/60"
                >
                  ล่าสุด: {{ resumeMeta(c).lastWatched }}
                </span>
              </div>
            </div>
          </div>

          <!-- Resume detail -->
          <div
            v-if="resumeMeta(c).lesson"
            class="mt-5 rounded-2xl border border-white/10 bg-black/20 p-4"
          >
            <div class="flex items-start justify-between gap-3">
              <div class="min-w-0">
                <p class="text-sm text-white/60">เรียนถึง</p>
                <p class="font-extrabold truncate">
                  {{ resumeMeta(c).lesson?.title }}
                </p>
                <p class="text-xs text-white/55 mt-1">
                  เวลา {{ resumeMeta(c).currentPretty }} / {{ resumeMeta(c).durationPretty }}
                </p>
                <p class="text-xs text-white/45 mt-2">
                  เนื้อหา: {{ resumeMeta(c).note || '—' }}
                </p>
              </div>

              <div class="shrink-0 text-right">
                <p class="text-xs text-white/60">Progress</p>
                <p class="text-xl font-extrabold text-pink-200">
                  {{ Math.round((c.progress ?? 0) * 100) }}%
                </p>
              </div>
            </div>

            <div class="mt-4">
              <div class="flex items-center justify-between text-xs text-white/50">
                <span>{{ resumeMeta(c).currentPretty }}</span>
                <span>{{ resumeMeta(c).durationPretty }}</span>
              </div>
              <div class="mt-2 h-2 rounded-full bg-white/10 overflow-hidden">
                <div
                  class="h-full rounded-full bg-gradient-to-r from-pink-400/90 to-purple-400/90"
                  :style="{ width: `${resumeMeta(c).lessonPct}%` }"
                />
              </div>
            </div>
          </div>

          <!-- No resume yet -->
          <div
            v-else
            class="mt-5 rounded-2xl border border-white/10 bg-black/20 p-4"
          >
            <p class="font-semibold">ยังไม่ได้เริ่มเรียน</p>
            <p class="text-white/60 text-sm mt-1">กด “เริ่มเรียน” เพื่อเข้าไปที่บทแรก</p>
          </div>

          <!-- Actions -->
          <div class="mt-5 grid grid-cols-2 gap-2">
            <!-- ✅ แก้ตรงนี้: เรียนต่อจะส่ง lesson + t ถ้ามี resume -->
            <NuxtLink
              :to="continueTo(c)"
              class="inline-flex items-center justify-center gap-2 rounded-2xl px-4 py-3
                     bg-pink-500/90 hover:bg-pink-500 transition text-sm font-extrabold"
            >
              ▶ {{ c.resume ? 'เรียนต่อ' : 'เริ่มเรียน' }}
            </NuxtLink>

            <button
              class="inline-flex items-center justify-center gap-2 rounded-2xl px-4 py-3
                     border border-white/10 bg-white/[0.06] hover:bg-white/10 transition text-sm font-semibold"
              @click="contactTeacher(c)"
            >
              ✉ ติดต่อผู้สอน
            </button>
          </div>

          <!-- Extra -->
          <div class="mt-3 flex items-center justify-between text-xs text-white/50">
            <span>Instructor: {{ c.teacher?.name || '—' }}</span>
            <span v-if="c.teacher?.responseTime">ตอบกลับ ~{{ c.teacher.responseTime }}</span>
            <span v-else>Support</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Contact modal (UI) -->
    <div
      v-if="contact.open"
      class="fixed inset-0 z-50 flex items-center justify-center p-6"
    >
      <div class="absolute inset-0 bg-black/70" @click="contact.open = false"></div>

      <div class="relative w-full max-w-lg rounded-3xl border border-white/10 bg-white/[0.08] backdrop-blur-xl p-6">
        <div class="flex items-start justify-between gap-4">
          <div>
            <p class="text-white/60 text-sm">ติดต่อผู้สอน</p>
            <p class="text-xl font-extrabold">{{ contact.course?.title }}</p>
            <p class="text-white/60 text-sm mt-1">
              {{ contact.course?.teacher?.name || 'Instructor' }}
            </p>
          </div>

          <button
            class="rounded-2xl px-3 py-2 border border-white/10 bg-black/30 hover:bg-white/10 transition text-sm font-semibold"
            @click="contact.open = false"
          >
            Close
          </button>
        </div>

        <div class="mt-5 rounded-2xl border border-white/10 bg-black/20 p-4">
          <p class="text-sm font-semibold">ข้อความ</p>
          <textarea
            v-model="contact.message"
            rows="4"
            class="mt-2 w-full rounded-2xl border border-white/10 bg-black/30 px-4 py-3 text-sm
                   outline-none focus:border-pink-400/40 placeholder:text-white/35"
            placeholder="พิมพ์คำถามของคุณ... เช่น ขอเอกสารประกอบบทเรียน / สอบถามการบ้าน"
          />
          <p class="text-xs text-white/45 mt-2">
            *ตอนนี้เป็น UI mock — จะทำให้ส่งจริงค่อยผูก backend หรือส่งไป Discord/LINE/Email ได้
          </p>
        </div>

        <div class="mt-4 grid grid-cols-2 gap-2">
          <button
            class="rounded-2xl px-4 py-3 bg-pink-500/90 hover:bg-pink-500 transition text-sm font-extrabold"
            @click="sendMessage()"
          >
            ส่งข้อความ
          </button>

          <a
            v-if="contact.course?.teacher?.contactUrl"
            :href="contact.course.teacher.contactUrl"
            target="_blank"
            class="rounded-2xl px-4 py-3 border border-white/10 bg-white/[0.06] hover:bg-white/10 transition text-sm font-semibold inline-flex items-center justify-center"
          >
            เปิดช่องทางติดต่อ
          </a>

          <button
            v-else
            class="rounded-2xl px-4 py-3 border border-white/10 bg-white/[0.06] hover:bg-white/10 transition text-sm font-semibold"
            @click="copySupport()"
          >
            คัดลอกอีเมลซัพพอร์ต
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
definePageMeta({ middleware: [] })

type Lesson = { id: string; title: string; time: string; videoUrl: string }
type Course = {
  id: string
  title: string
  level?: string
  image: string
  progress?: number
  curriculum: Lesson[]
  resume?: {
    lessonId: string
    currentSec: number
    lessonDurationSec: number
    lastWatched?: string
    note?: string
  }
  teacher?: {
    name: string
    responseTime?: string
    contactUrl?: string
    supportEmail?: string
  }
}

const courses = ref<Course[]>([
  {
    id: 'English for Communication',
    title: 'English for Communication',
    level: 'Beginner',
    image: 'https://i.ytimg.com/vi/auBbCFDcFXI/hq720.jpg?sqp=-oaymwEhCK4FEIIDSFryq4qpAxMIARUAAAAAGAElAADIQj0AgKJD&rs=AOn4CLCZOeGm_-4BoZNH1WlIJivg3MZf0Q',
    progress: 0.35,
    teacher: {
      name: 'Teacher May',
      responseTime: '2-6 ชม.',
      contactUrl: 'https://example.com/contact',
      supportEmail: 'support@laernc.com'
    },
    curriculum: [
      { id: 'l1', title: 'Airport Basics', time: '06:30', videoUrl: '/videos/airport.mp4' },
      { id: 'l2', title: 'Hotel Check-in', time: '08:10', videoUrl: '/videos/hotel.mp4' },
      { id: 'l3', title: 'Asking for Directions', time: '07:40', videoUrl: '/videos/directions.mp4' }
    ],
    resume: {
      lessonId: 'l2',
      currentSec: 285,
      lessonDurationSec: 490,
      lastWatched: 'Yesterday',
      note: 'ประโยคที่ใช้ตอนเช็คอิน: “I have a reservation under…”'
    }
  },
  {
    id: 'english-interview',
    title: 'English for Job Interviews',
    level: 'Intermediate',
    image: 'https://i.ytimg.com/vi/JEJlzFftb44/maxresdefault.jpg',
    progress: 0.1,
    teacher: {
      name: 'Coach James',
      responseTime: 'ภายใน 24 ชม.',
      supportEmail: 'support@laernc.com'
    },
    curriculum: [
      { id: 'l1', title: 'Tell me about yourself', time: '09:20', videoUrl: '/videos/interview1.mp4' },
      { id: 'l2', title: 'Strengths & Weaknesses', time: '10:05', videoUrl: '/videos/interview2.mp4' }
    ],
    resume: {
      lessonId: 'l1',
      currentSec: 92,
      lessonDurationSec: 560,
      lastWatched: '2 days ago',
      note: 'โครงสร้างตอบ: Present → Past → Future (PPF)'
    }
  }
])

function secToPretty(sec: number) {
  const s = Math.max(0, Math.floor(sec))
  const mm = String(Math.floor(s / 60)).padStart(2, '0')
  const ss = String(s % 60).padStart(2, '0')
  return `${mm}:${ss}`
}

function resumeMeta(c: Course) {
  const r = c.resume
  const lesson = r ? c.curriculum.find(l => l.id === r.lessonId) : null
  const currentPretty = r ? secToPretty(r.currentSec) : '00:00'
  const durationPretty = r ? secToPretty(r.lessonDurationSec) : '00:00'
  const lessonPct = r && r.lessonDurationSec > 0
    ? Math.min(100, Math.round((r.currentSec / r.lessonDurationSec) * 100))
    : 0

  return {
    lesson,
    currentPretty,
    durationPretty,
    lessonPct,
    lastWatched: r?.lastWatched,
    note: r?.note
  }
}

/**
 * ✅ สำคัญ: ปุ่ม “เรียนต่อ”
 * - ถ้ามี resume -> ส่ง lesson + t ไปให้หน้า player
 * - ถ้าไม่มี resume -> เข้าไปหน้า player ปกติ
 */
function continueTo(c: Course) {
  if (c.resume?.lessonId) {
    return {
      path: `/my-courses/${c.id}`,
      query: {
        lesson: c.resume.lessonId,
        t: String(c.resume.currentSec || 0)
      }
    }
  }
  return { path: `/my-courses/${c.id}` }
}

const contact = reactive({
  open: false,
  course: null as Course | null,
  message: ''
})

function contactTeacher(c: Course) {
  contact.open = true
  contact.course = c
  contact.message = `สวัสดีครับ/ค่ะ อยากสอบถามเกี่ยวกับคอร์ส "${c.title}"\n\nคำถาม: `
}

function sendMessage() {
  console.log('send message:', { course: contact.course?.id, message: contact.message })
  contact.open = false
}

async function copySupport() {
  const email = contact.course?.teacher?.supportEmail || 'support@laernc.com'
  try {
    await navigator.clipboard.writeText(email)
  } catch {
    // ignore
  }
  contact.open = false
}
</script>
