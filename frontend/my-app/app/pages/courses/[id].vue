<template>
  <div class="min-h-screen bg-black text-white">
    <!-- Background glow -->
    <div class="pointer-events-none fixed inset-0 overflow-hidden">
      <div class="absolute -top-40 -left-40 h-[520px] w-[520px] rounded-full bg-pink-500/25 blur-3xl"></div>
      <div class="absolute -bottom-40 -right-40 h-[520px] w-[520px] rounded-full bg-purple-500/20 blur-3xl"></div>
      <div class="absolute left-1/2 top-1/2 h-[720px] w-[720px] -translate-x-1/2 -translate-y-1/2 rounded-full bg-cyan-500/10 blur-3xl"></div>
    </div>

    <div class="relative max-w-7xl mx-auto px-6 py-10">
      <!-- Back -->
      <NuxtLink
        to="/courses/english"
        class="inline-flex items-center gap-2 text-white/70 hover:text-pink-200 font-semibold mb-6 transition"
      >
        ← Back to courses
      </NuxtLink>

      <div v-if="course" class="grid grid-cols-1 lg:grid-cols-12 gap-8">
        <!-- LEFT -->
        <div class="lg:col-span-8 space-y-6">
          <!-- Hero -->
          <div
            class="rounded-3xl overflow-hidden border border-white/10 bg-white/[0.06] backdrop-blur-xl
                   shadow-[0_18px_60px_-40px_rgba(0,0,0,0.85)]"
          >
            <!-- video / image -->
            <div v-if="course.previewYoutubeId" class="relative w-full aspect-video">
              <iframe
                class="absolute inset-0 w-full h-full"
                :src="`https://www.youtube.com/embed/${course.previewYoutubeId}?rel=0&modestbranding=1`"
                title="Course Preview"
                frameborder="0"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                allowfullscreen
              />
              <div class="pointer-events-none absolute inset-0 bg-gradient-to-t from-black/85 via-black/25 to-transparent"></div>
            </div>

            <div v-else class="relative">
              <img :src="course.image" class="w-full h-72 object-cover" alt="banner" />
              <div class="pointer-events-none absolute inset-0 bg-gradient-to-t from-black/85 via-black/25 to-transparent"></div>
            </div>

            <div class="p-6 md:p-8">
              <p
                class="inline-flex items-center gap-2 rounded-full border border-white/10 bg-white/5
                       px-3 py-1 text-xs font-semibold text-white/80"
              >
                ✨ Premium course
              </p>

              <h1 class="mt-4 text-2xl md:text-3xl font-extrabold tracking-tight">
                {{ course.title }}
              </h1>

              <p class="text-white/70 mt-2">
                {{ course.subtitle }}
              </p>

              <div class="mt-4 flex flex-wrap gap-2 text-sm">
                <span class="px-3 py-1 rounded-full bg-pink-500/15 text-pink-200 border border-pink-500/25">
                  {{ course.level }}
                </span>
                <span class="px-3 py-1 rounded-full bg-white/5 text-white/75 border border-white/10">
                  ⏱ {{ course.duration }} ชม.
                </span>
                <span class="px-3 py-1 rounded-full bg-white/5 text-white/75 border border-white/10">
                  🎥 {{ course.lessons }} บทเรียน
                </span>
              </div>

              <p class="text-sm text-white/55 mt-4">
                {{ course.teacher }}
              </p>
            </div>
          </div>

          <!-- suitable / what you get -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div
              class="rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl p-6
                     shadow-[0_18px_60px_-48px_rgba(0,0,0,0.85)]"
            >
              <h2 class="font-extrabold text-white mb-3">คอร์สนี้เหมาะกับใคร</h2>
              <ul class="space-y-2">
                <li v-for="(s, i) in course.suitableFor" :key="i" class="flex gap-2 text-white/75">
                  <span class="text-pink-300 mt-1">✓</span>
                  <span>{{ s }}</span>
                </li>
              </ul>
            </div>

            <div
              class="rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl p-6
                     shadow-[0_18px_60px_-48px_rgba(0,0,0,0.85)]"
            >
              <h2 class="font-extrabold text-white mb-3">สิ่งที่จะได้รับ</h2>
              <ul class="space-y-2">
                <li v-for="(w, i) in course.whatYouGet" :key="i" class="flex gap-2 text-white/75">
                  <span class="text-emerald-300 mt-1">✓</span>
                  <span>{{ w }}</span>
                </li>
              </ul>
            </div>
          </div>

          <!-- Companies -->
          <div
            class="rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl p-6
                   shadow-[0_18px_60px_-48px_rgba(0,0,0,0.85)]"
          >
            <p class="font-extrabold text-white mb-4">องค์กรที่ให้ความไว้วางใจ</p>
            <div class="flex flex-wrap gap-3">
              <span
                v-for="(c, i) in course.companies"
                :key="i"
                class="px-4 py-2 rounded-2xl bg-white/5 border border-white/10 text-white/80 text-sm font-semibold
                       hover:bg-white/10 transition"
              >
                {{ c }}
              </span>
            </div>
          </div>

          <!-- Curriculum -->
          <div
            class="rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl p-6
                   shadow-[0_18px_60px_-40px_rgba(0,0,0,0.85)]"
          >
            <h2 class="text-lg font-extrabold text-white mb-4">เนื้อหาคอร์ส</h2>

            <div class="divide-y divide-white/10 border border-white/10 rounded-2xl overflow-hidden bg-black/20">
              <button
                v-for="(l, i) in course.curriculum"
                :key="i"
                @click="toggle(i)"
                class="w-full text-left px-5 py-4 hover:bg-white/5 transition flex items-center justify-between"
              >
                <div class="flex items-center gap-3">
                  <span
                    class="w-8 h-8 rounded-xl bg-pink-500/15 text-pink-200 border border-pink-500/25
                           flex items-center justify-center font-extrabold"
                  >
                    {{ i + 1 }}
                  </span>
                  <span class="font-semibold text-white/90">{{ l.title }}</span>
                </div>

                <div class="flex items-center gap-3">
                  <span class="text-sm text-white/55">{{ l.time }}</span>
                  <span class="text-white/50">
                    {{ openIndex === i ? '−' : '+' }}
                  </span>
                </div>
              </button>

              <div
                v-for="(l, i) in course.curriculum"
                :key="'detail-'+i"
                v-show="openIndex === i"
                class="px-5 pb-4 text-sm text-white/70"
              >
                เนื้อหาบทเรียนนี้อธิบายแบบละเอียด พร้อมตัวอย่างใช้งานจริง
              </div>
            </div>
          </div>
        </div>

        <!-- RIGHT (sticky card) -->
        <aside class="lg:col-span-4">
          <div class="lg:sticky lg:top-6">
            <div
              class="rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl p-6
                     shadow-[0_25px_90px_-60px_rgba(0,0,0,0.95)]"
            >
              <p class="text-sm text-white/55">ราคา</p>

              <div class="mt-2 flex items-end gap-2">
                <p class="text-3xl font-extrabold text-pink-300">
                  ฿{{ course.price.toLocaleString() }}
                </p>
                <span class="text-xs text-white/45 mb-1">THB</span>
              </div>

              <!-- ✅ NEW: cart actions -->
              <div class="mt-5 grid gap-3">
                <button
                  type="button"
                  class="w-full rounded-2xl py-3 font-extrabold text-white
                         bg-gradient-to-r from-pink-500 via-purple-500 to-sky-500
                         shadow-lg shadow-pink-500/15 hover:opacity-95 transition"
                  @click="addToCart"
                >
                  เพิ่มลงตะกร้า
                </button>

                <NuxtLink
                  to="/cart"
                  class="w-full text-center rounded-2xl py-3 font-extrabold
                         border border-white/15 bg-white/5 hover:bg-white/10 transition"
                >
                  ไปที่ตะกร้า →
                </NuxtLink>

                <button
                  type="button"
                  class="w-full rounded-2xl py-3 font-extrabold
                         border border-white/15 bg-white/5 hover:bg-white/10 transition"
                >
                  เพิ่มในรายการโปรด
                </button>
              </div>

              <div class="mt-6 rounded-2xl p-4 border border-white/10 bg-black/20">
                <p class="text-sm font-extrabold text-white mb-3">สิทธิ์ที่ได้รับ</p>
                <ul class="space-y-2">
                  <li
                    v-for="(h, i) in course.highlights"
                    :key="i"
                    class="flex gap-2 text-sm text-white/75"
                  >
                    <span class="text-emerald-300">✓</span>
                    <span>{{ h }}</span>
                  </li>
                </ul>
              </div>

              <p class="text-xs text-white/45 mt-4">
                * ดูบทเรียนซ้ำได้ไม่จำกัด • รับใบประกาศเมื่อเรียนจบ
              </p>
            </div>
          </div>
        </aside>
      </div>

      <!-- not found -->
      <div
        v-else
        class="max-w-3xl mx-auto rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-xl
               shadow-[0_25px_90px_-60px_rgba(0,0,0,0.95)] p-10 text-center"
      >
        <h2 class="text-xl font-extrabold text-white">Course not found</h2>
        <p class="text-white/60 mt-2">ไม่พบคอร์สที่คุณเลือก</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()

// ✅ ใช้ตะกร้าที่ทำไว้แบบไม่ใช้ Pinia
const cart = useCart()

// ✅ toast (ถ้ามี Nuxt UI จะขึ้นสวยมาก)
// ถ้าบางโปรเจคไม่มี useToast ก็ไม่เป็นไร โค้ดด้านล่างจะ fallback
let toast
try { toast = useToast?.() } catch (e) { toast = null }

const courses = [
  {
    id: '1',
    title: 'เขียนภาษาอังกฤษธุรกิจให้ตรงใจ',
    subtitle: 'ฝึกเขียนอีเมลและข้อความทางธุรกิจแบบมืออาชีพ',
    teacher: 'ผู้สอน: Teacher Name',
    price: 999,
    duration: 6,
    lessons: 12,
    level: 'Beginner',
    previewYoutubeId: 'HPL0xgIdKE8',
    image: 'https://i.ytimg.com/vi/auBbCFDcFXI/hq720.jpg?sqp=-oaymwEhCK4FEIIDSFryq4qpAxMIARUAAAAAGAElAADIQj0AgKJD&rs=AOn4CLCZOeGm_-4BoZNH1WlIJivg3MZf0Q',
    highlights: ['เรียนออนไลน์ได้ตลอดชีพ', 'มีใบประกาศนียบัตร', 'เอกสารประกอบการเรียน', 'สามารถดูซ้ำได้ไม่จำกัด'],
    suitableFor: ['คนทำงานที่ต้องเขียนอีเมลภาษาอังกฤษ', 'นักศึกษาที่อยากพัฒนาการเขียนเชิงธุรกิจ', 'ผู้ที่ต้องติดต่อกับลูกค้าต่างชาติ'],
    whatYouGet: ['เทคนิคการเขียน Business Email', 'โครงสร้างประโยคที่ถูกต้อง', 'ศัพท์ธุรกิจที่ใช้จริง', 'ตัวอย่างการเขียนที่นำไปใช้ได้ทันที'],
    companies: ['TOYOTA', 'TESLA', 'AMAZON', 'GOOGLE'],
    curriculum: [
      { title: 'Intro: Business English คืออะไร?', time: '10:22' },
      { title: 'Email Structure ที่ถูกต้อง', time: '18:40' },
      { title: 'Common Phrases สำหรับงานธุรกิจ', time: '22:11' },
      { title: 'การตอบกลับลูกค้าแบบมืออาชีพ', time: '27:05' },
      { title: 'สรุป + เทคนิคการฝึกเขียน', time: '12:15' }
    ]
  },
  {
    id: '2',
  title: 'พูดภาษาอังกฤษในการประชุมแบบมั่นใจ',
  subtitle: 'ฝึกพูดในที่ประชุม ตั้งคำถาม ตอบโต้ และพรีเซนต์แบบมืออาชีพ',
  teacher: 'ผู้สอน: Teacher Name',
  price: 1499,
  duration: 7,
  lessons: 14,
  level: 'Intermediate',
  previewYoutubeId: 'e7n2K5gR-rk',
  image: 'https://i.ytimg.com/vi/e7n2K5gR-rk/maxresdefault.jpg',

  highlights: [
    'เรียนออนไลน์ได้ตลอดชีพ',
    'ฝึกพูดด้วยสถานการณ์จริงในที่ทำงาน',
    'ไฟล์สรุปประโยคและคำศัพท์ประชุม',
    'มีใบประกาศนียบัตรหลังเรียนจบ'
  ],

  suitableFor: [
    'คนทำงานที่ต้องเข้าประชุมกับชาวต่างชาติ',
    'ผู้ที่อยากพูดให้ชัด มั่นใจ และตอบคำถามได้ไว',
    'ผู้ที่ต้องพรีเซนต์รายงาน/สรุปงานเป็นภาษาอังกฤษ'
  ],

  whatYouGet: [
    'ประโยคสำเร็จรูปที่ใช้ในการประชุมได้จริง',
    'เทคนิคพูดให้ดู Professional และไม่ติดขัด',
    'การตั้งคำถาม / ขอความเห็น / แทรกประเด็นอย่างสุภาพ',
    'การสรุปงานและนัดหมายครั้งถัดไปเป็นภาษาอังกฤษ'
  ],

  companies: [
    'MICROSOFT',
    'IBM',
    'DELOITTE',
    'UNILEVER'
  ],

  curriculum: [
    { title: 'Intro: Meeting English พื้นฐานที่ต้องรู้', time: '09:58' },
    { title: 'เริ่มประชุม + แนะนำตัวเองแบบมืออาชีพ', time: '16:40' },
    { title: 'ขอความเห็น / ขอให้พูดซ้ำ / ขอให้ช้าลง', time: '19:12' },
    { title: 'วิธีแทรกประเด็นและโต้แย้งอย่างสุภาพ', time: '23:55' },
    { title: 'การอัปเดตงาน (Project Update) ให้กระชับ', time: '18:05' },
    { title: 'ปิดประชุม + สรุปงาน + นัดหมายครั้งต่อไป', time: '13:30' }
  ]
  }
]

const course = computed(() => courses.find(c => c.id === String(route.params.id)))

const courseItem = computed(() => {
  if (!course.value) return null
  return {
    id: String(course.value.id),
    title: course.value.title,
    price: Number(course.value.price || 0),
    duration: Number(course.value.duration || 0),
    tag: course.value.level || 'Course',
    qty: 1,
    image: course.value.image || 'https://images.unsplash.com/photo-1522071820081-009f0129c71c?q=80&w=1200&auto=format&fit=crop'
  }
})

const addToCart = () => {
  if (!courseItem.value) return
  cart.add(courseItem.value)

  // แจ้งเตือน
  if (toast?.add) {
    toast.add({
      title: 'เพิ่มลงตะกร้าแล้ว ✅',
      description: courseItem.value.title,
      color: 'success'
    })
  } else {
    alert('เพิ่มลงตะกร้าแล้ว ✅')
  }
}

const openIndex = ref(null)
const toggle = (i) => {
  openIndex.value = openIndex.value === i ? null : i
}
</script>
