<template>
  <div class="min-h-screen bg-black text-white">
    <!-- Top Notice -->
    <header class="sticky top-0 z-50 backdrop-blur-xl bg-black/60 border-b border-white/10">
      <UBanner color="warning" id="example" title="This is a closable banner." close />
    </header>

    <!-- ✅ HERO (fixed background image) -->
    <section class="relative overflow-hidden">
      <div
        class="absolute inset-0 bg-cover bg-center"
        style="background-image: url('https://www.chetu.com/img/blogs/top-10-trends/8%20self-directed-learning.jpg')"
      />

      <div class="absolute inset-0 bg-gradient-to-b from-black/80 via-black/60 to-black"></div>

      <div class="pointer-events-none absolute -top-24 -left-24 h-72 w-72 rounded-full bg-pink-500/25 blur-3xl"></div>
      <div class="pointer-events-none absolute -bottom-24 -right-24 h-72 w-72 rounded-full bg-purple-500/20 blur-3xl"></div>

      <UContainer class="relative py-20 md:py-28">
        <div class="max-w-2xl">
          <p class="inline-flex items-center gap-2 rounded-full border border-white/15 bg-white/5 px-4 py-2 text-xs text-white/80">
            ✨ Learn smarter • Build skills • Get certified
          </p>

          <h1 class="mt-5 text-4xl md:text-5xl font-extrabold tracking-tight">
            Let us help you!
          </h1>

          <p class="mt-4 text-white/80 text-base md:text-lg leading-relaxed">
            Find courses, tutorials, and learning paths that match your goals — from beginner to pro.
          </p>

          <!-- Search -->
          <div class="mt-8 flex gap-2 max-w-xl">
            <UInput
              placeholder="Search courses..."
              class="flex-1"
              :ui="{
                base: 'bg-white/10 backdrop-blur-xl text-white placeholder:text-white/50 border border-white/15 rounded-2xl',
              }"
            />
            <UButton
              icon="i-lucide-search"
              size="md"
              color="warning"
              variant="solid"
              class="rounded-2xl shadow-lg shadow-pink-500/10"
            />
          </div>

          <!-- Quick stats -->
          <div class="mt-8 grid grid-cols-3 gap-3 max-w-xl">
            <div class="rounded-2xl border border-white/10 bg-white/5 px-4 py-3">
              <p class="text-xs text-white/60">Courses</p>
              <p class="text-lg font-bold">120+</p>
            </div>
            <div class="rounded-2xl border border-white/10 bg-white/5 px-4 py-3">
              <p class="text-xs text-white/60">Instructors</p>
              <p class="text-lg font-bold">35+</p>
            </div>
            <div class="rounded-2xl border border-white/10 bg-white/5 px-4 py-3">
              <p class="text-xs text-white/60">Learners</p>
              <p class="text-lg font-bold">8k+</p>
            </div>
          </div>
        </div>
      </UContainer>
    </section>

    <!-- Tags -->
    <section class="bg-black py-10">
      <UContainer>
        <div class="flex items-center justify-between gap-4 mb-5">
          <p class="text-sm text-white/70">What are you looking for?</p>
          <p class="text-xs text-white/40">Tip: click tags to filter (optional)</p>
        </div>

        <div class="flex flex-wrap gap-2">
          <button
            v-for="(t, i) in tags"
            :key="i"
            class="group inline-flex items-center gap-2 rounded-full px-4 py-2 text-sm
                   border border-white/10 bg-white/5 hover:bg-white/10
                   transition-all duration-200"
          >
            <span class="h-2 w-2 rounded-full bg-pink-400 group-hover:scale-125 transition"></span>
            <span class="text-white/90">{{ t }}</span>
          </button>
        </div>
      </UContainer>
    </section>
    <!-- Cards -->
    <section class="bg-black py-6">
      <UContainer class="max-w-7xl">
        <div class="flex items-end justify-between gap-6 mb-6">
          <div>
            <h2 class="text-2xl font-bold">Trending now</h2>
            <p class="text-sm text-white/70 mt-1">Newest updates & community favorites</p>
          </div>

          <div class="hidden md:flex items-center gap-2">
            <button class="rounded-xl border border-white/10 bg-white/5 px-4 py-2 text-sm hover:bg-white/10 transition">
              Latest
            </button>
            <button class="rounded-xl border border-white/10 bg-white/5 px-4 py-2 text-sm hover:bg-white/10 transition">
              Popular
            </button>
          </div>
        </div>

        <div class="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
          <NuxtLink
            v-for="post in posts"
            :key="post.slug + post.date"
            :to="`/blog/${post.slug}`"
            class="group"
          >
            <div
              class="relative overflow-hidden rounded-3xl border border-white/10 bg-white/5
                     shadow-[0_10px_40px_-20px_rgba(0,0,0,0.7)]
                     transition-all duration-300 hover:-translate-y-1 hover:bg-white/10"
            >
              <div class="relative">
                <img
                  :src="post.image"
                  :alt="post.title"
                  class="h-52 w-full object-cover transition-transform duration-500 group-hover:scale-110"
                />
                <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent"></div>

                <div class="absolute left-4 top-4">
                  <span class="rounded-full bg-pink-500/20 border border-pink-500/30 px-3 py-1 text-xs text-pink-100 backdrop-blur">
                    Update
                  </span>
                </div>
              </div>

              <div class="p-5">
                <p class="text-xs text-white/55">{{ post.date }}</p>

                <h3 class="mt-1 text-lg font-semibold text-white transition-colors duration-300 group-hover:text-pink-300">
                  {{ post.title }}
                </h3>

                <p class="mt-2 text-sm text-white/70 line-clamp-2">
                  {{ post.description }}
                </p>

                <div class="mt-4 flex items-center justify-between">
                  <span class="text-xs text-white/50">Read more</span>
                  <span class="inline-flex items-center gap-1 text-sm font-medium text-pink-300 group-hover:gap-2 transition-all">
                    View <span class="text-white/50">→</span>
                  </span>
                </div>
              </div>
            </div>
          </NuxtLink>
        </div>
      </UContainer>
    </section>

    

    <!-- Discount -->
    <section class="bg-black py-16">
      <UContainer class="grid md:grid-cols-2 items-center gap-8">
        <div>
          <p class="inline-flex items-center rounded-full border border-white/10 bg-white/5 px-4 py-2 text-xs text-white/70">
            Limited time offer
          </p>
          <h2 class="text-3xl md:text-4xl font-extrabold mt-4">
            Smart learning,<br />smarter savings
          </h2>
          <p class="text-sm text-white/70 mt-3 mb-6 max-w-md">
            Subscribe to unlock premium content and save more on learning bundles.
          </p>
          <UButton color="error" class="rounded-2xl">Learn more</UButton>
        </div>

        <div class="flex md:justify-end">
          <div class="relative rounded-3xl border border-white/10 bg-white/5 p-8 backdrop-blur-xl">
            <div class="absolute -top-10 -right-10 h-32 w-32 rounded-full bg-pink-500/20 blur-2xl"></div>
            <p class="text-sm text-white/60">Up to</p>
            <p class="text-7xl font-extrabold text-pink-300 leading-none">50%</p>
            <p class="text-sm text-white/60 mt-2">off selected plans</p>
          </div>
        </div>
      </UContainer>
    </section>

    <!-- Icon Grid -->
    <section class="bg-black py-14">
      <UContainer>
        <div class="flex items-end justify-between mb-6">
          <h3 class="text-xl font-bold">Trusted by teams</h3>
          <p class="text-sm text-white/60">Partners & communities</p>
        </div>

        <div class="grid grid-cols-2 sm:grid-cols-4 gap-4">
          <div
            v-for="i in 8"
            :key="i"
            class="h-20 rounded-3xl border border-white/10 bg-white/5
                   flex items-center justify-center text-2xl font-extrabold
                   hover:bg-white/10 transition"
          >
            G
          </div>
        </div>
      </UContainer>
    </section>

    <!-- ✅ Testimonials -->
    <section class="bg-black py-16">
      <UContainer class="max-w-7xl">
        <div class="flex items-end justify-between mb-8">
          <div>
            <h3 class="text-2xl font-bold">What learners say</h3>
            <p class="text-sm text-white/70 mt-1">Real feedback from people who learn with LernC</p>
          </div>
          <NuxtLink to="/courses" class="text-sm text-pink-300 hover:text-pink-200 transition">
            Browse courses →
          </NuxtLink>
        </div>

        <div class="grid gap-6 md:grid-cols-3">
          <div
            v-for="t in testimonials"
            :key="t.name"
            class="group rounded-3xl border border-white/10 bg-white/5 p-6
                   shadow-[0_10px_40px_-28px_rgba(0,0,0,0.9)]
                   hover:bg-white/10 hover:-translate-y-1 transition-all duration-300"
          >
            <div class="flex items-center gap-3">
              <img :src="t.avatar" class="h-11 w-11 rounded-full object-cover border border-white/10" />
              <div class="min-w-0">
                <p class="font-semibold leading-tight">{{ t.name }}</p>
                <p class="text-xs text-white/60">{{ t.role }}</p>
              </div>
            </div>

            <div class="mt-4 flex items-center gap-1">
              <span
                v-for="i in 5"
                :key="i"
                class="text-sm"
                :class="i <= Math.round(t.stars) ? 'text-pink-300' : 'text-white/20'"
              >
                ★
              </span>
              <span class="text-xs text-white/50 ml-2">{{ t.stars.toFixed(1) }}/5</span>
            </div>

            <p class="mt-4 text-sm text-white/75 leading-relaxed line-clamp-4">
              “{{ t.quote }}”
            </p>

            <div class="mt-5 flex items-center justify-between">
              <span class="text-xs text-white/45">{{ t.course }}</span>
              <span class="text-xs text-white/45 group-hover:text-pink-200 transition">Verified</span>
            </div>
          </div>
        </div>
      </UContainer>
    </section>

    <!-- ✅ Final CTA (ก่อน Footer) -->
    <section class="bg-black pb-14">
      <UContainer class="max-w-7xl">
        <div
          class="relative overflow-hidden rounded-[32px] border border-white/10
                 bg-gradient-to-r from-pink-500/20 via-purple-500/20 to-sky-500/20
                 p-8 md:p-10 shadow-[0_25px_90px_-55px_rgba(0,0,0,0.95)]"
        >
          <div class="pointer-events-none absolute -top-20 -left-20 h-72 w-72 rounded-full bg-pink-500/25 blur-3xl"></div>
          <div class="pointer-events-none absolute -bottom-24 -right-24 h-72 w-72 rounded-full bg-sky-500/20 blur-3xl"></div>
          <div class="pointer-events-none absolute inset-0 opacity-60 bg-gradient-to-br from-white/10 via-transparent to-transparent"></div>

          <div class="relative flex flex-col md:flex-row md:items-center md:justify-between gap-6">
            <div class="max-w-2xl">
              <p class="inline-flex items-center rounded-full border border-white/10 bg-white/5 px-4 py-2 text-xs text-white/70">
                Ready to level up?
              </p>

              <h3 class="mt-4 text-3xl md:text-4xl font-extrabold leading-tight">
                Start learning today — and build real skills.
              </h3>

              <p class="mt-3 text-sm md:text-base text-white/75">
                Join thousands of learners and follow learning paths that actually help you improve.
              </p>
            </div>

            <div class="flex flex-col sm:flex-row gap-3">
              <NuxtLink
                to="/register"
                class="inline-flex items-center justify-center rounded-2xl px-6 py-3 font-bold
                       bg-gradient-to-r from-pink-500 via-purple-500 to-sky-500
                       shadow-lg shadow-pink-500/15 hover:opacity-95 transition"
              >
                Sign up free
              </NuxtLink>

              <NuxtLink
                to="/courses"
                class="inline-flex items-center justify-center rounded-2xl px-6 py-3 font-bold
                       border border-white/15 bg-white/5 hover:bg-white/10 transition"
              >
                Browse courses →
              </NuxtLink>
            </div>
          </div>
        </div>
      </UContainer>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const tags = [
  'English',
  'Business',
  'Speaking',
  'Listening',
  'Interview',
  'Grammar',
  'Writing',
  'Beginner',
  'Advanced'
]

const categories = [
  { title: 'English', desc: 'Speaking, listening, interview, grammar', count: 32 },
  { title: 'Business', desc: 'Presentation, email, communication', count: 18 },
  { title: 'Tech', desc: 'Nuxt, Vue, UI, frontend foundations', count: 22 },
  { title: 'Career', desc: 'CV, interview, workplace skills', count: 15 }
]

const testimonials = [
  {
    name: 'Natthanon K.',
    role: 'Student • Beginner',
    stars: 5,
    quote: 'บทเรียนสั้น กระชับ เข้าใจง่ายมาก ทำตามแล้วเห็นผลจริง เหมาะกับคนเริ่มต้น',
    course: 'English Speaking Basics',
    avatar: 'https://i.pravatar.cc/120?img=12'
  },
  {
    name: 'Ploy S.',
    role: 'Designer • Intermediate',
    stars: 4.8,
    quote: 'UI สวยมาก ใช้งานลื่น เรียนแล้วไม่รู้สึกเบื่อ มีเส้นทางการเรียนชัดเจน',
    course: 'Creative Learning Path',
    avatar: 'https://i.pravatar.cc/120?img=32'
  },
  {
    name: 'Boss T.',
    role: 'Job seeker • Career',
    stars: 4.9,
    quote: 'คอร์สสัมภาษณ์งานช่วยเยอะมาก ได้คำตอบที่ใช้ได้จริง ตอนนี้มั่นใจขึ้นมาก',
    course: 'Interview & Workplace English',
    avatar: 'https://i.pravatar.cc/120?img=56'
  }
]

const posts = ref([
  {
    title: 'เทรนด์ UX/UI ปี 2025 ที่นักออกแบบต้องรู้',
    slug: 'ui-ux-trends-2025',
    description: 'รวมเทรนด์ดีไซน์ที่มาแรง เช่น Liquid Glass, micro interaction และ motion design',
    image: 'https://dmit.co.th/wp-content/uploads/2019/05/What-is-UX-UI.jpg',
    date: '2024-11-25'
  },
  {
    title: 'ทำไมเว็บโหลดช้าถึงทำให้ยอดขายตก',
    slug: 'website-speed-matters',
    description: 'เว็บช้าทำให้คนปิดหนี, SEO ตก และยอดขายลด พร้อมวิธีแก้เบื้องต้น',
    image: 'https://images.unsplash.com/photo-1461749280684-dccba630e2f6?q=80&w=1400&auto=format&fit=crop',
    date: '2024-11-04'
  },
  {
    title: '7 เทคนิคทำหน้าเว็บให้ดู Premium แบบมืออาชีพ',
    slug: 'premium-web-design-tips',
    description: 'ทำเว็บให้ดูแพงขึ้นด้วย typography, spacing, shadow และ animation แบบพอดี',
    image: 'https://images.unsplash.com/photo-1522202176988-66273c2fd55f?q=80&w=1400&auto=format&fit=crop',
    date: '2024-08-22'
  },
  {
    title: 'Portfolio สำหรับเด็กฝึกงาน ทำยังไงให้ดูโปร',
    slug: 'portfolio-for-intern',
    description: 'รวมสิ่งที่ควรมีใน portfolio เช่น โปรเจกต์จริง, GitHub, และคำอธิบายที่น่าเชื่อถือ',
    image: 'https://images.unsplash.com/photo-1517180102446-f3ece451e9d8?q=80&w=1400&auto=format&fit=crop',
    date: '2024-06-10'
  },
  {
    title: 'ออกแบบหน้า Checkout ยังไงให้คนกดซื้อเยอะขึ้น',
    slug: 'checkout-boost-conversion',
    description: 'ลดขั้นตอน เพิ่มความมั่นใจ และทำ CTA ให้ชัด ช่วยเพิ่ม conversion ได้จริง',
    image: 'https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?q=80&w=1400&auto=format&fit=crop',
    date: '2024-06-14'
  },
  {
    title: 'เริ่มทำเว็บต้องมีอะไรบ้าง?',
    slug: 'online-course-website-features',
    description: 'แนะนำฟีเจอร์สำคัญ เช่น ระบบซื้อคอร์ส, My Courses, เรียนวิดีโอ, ใบประกาศ และหลังบ้าน',
    image: 'https://img.uxcel.com/cdn-cgi/image/format=auto/tags/world-wide-web-1721717394647-2x.jpg',
    date: '2024-06-20'
  }
])
</script>
