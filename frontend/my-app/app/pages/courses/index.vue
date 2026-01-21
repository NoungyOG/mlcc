<template>
  <div class="min-h-screen bg-black text-white">
    <!-- Hero (FIXED: no repeat, cover) -->
    <section
      class="relative overflow-hidden bg-cover bg-center bg-no-repeat"
      style="background-image: url('https://www.chetu.com/img/blogs/top-10-trends/8%20self-directed-learning.jpg')"
    >
      <!-- overlay -->
      <div class="absolute inset-0 bg-gradient-to-b from-black/85 via-black/60 to-black"></div>

      <!-- glow blobs -->
      <div class="pointer-events-none absolute -top-24 -left-24 h-72 w-72 rounded-full bg-pink-500/25 blur-3xl"></div>
      <div class="pointer-events-none absolute -bottom-24 -right-24 h-72 w-72 rounded-full bg-purple-500/20 blur-3xl"></div>

      <div class="relative max-w-7xl mx-auto px-6 py-16 md:py-22">
        <div class="max-w-3xl">
          <p
            class="inline-flex items-center gap-2 rounded-full border border-white/15 bg-white/5 px-4 py-2 text-xs text-white/80"
          >
            ✨ Learn smarter • Build skills • Get certified
          </p>

          <h1 class="mt-5 text-4xl md:text-5xl font-extrabold tracking-tight">
            คอร์สทั้งหมด
          </h1>

          <p class="mt-4 text-white/80 text-base md:text-lg leading-relaxed max-w-2xl">
            เลือกคอร์สที่สนใจ พร้อมค้นหาและกรองตามหมวดหมู่/ระดับ/ราคาได้
          </p>

          <!-- Search + Sort (Glass) -->
          <div class="mt-8 grid gap-3 md:grid-cols-[1fr,260px] max-w-3xl">
            <UInput
              v-model="search"
              placeholder="ค้นหาคอร์สที่คุณสนใจ..."
              size="lg"
              icon="i-heroicons-magnifying-glass-20-solid"
              :ui="{
                base: 'bg-white/10 backdrop-blur-xl text-white placeholder:text-white/50 border border-white/15 rounded-2xl'
              }"
            />
            <USelect
              v-model="sortBy"
              :options="sortOptions"
              size="lg"
              :ui="{
                base: 'bg-white/10 backdrop-blur-xl text-white border border-white/15 rounded-2xl'
              }"
            />
          </div>

          <!-- Quick stats -->
          <div class="mt-8 grid grid-cols-3 gap-3 max-w-3xl">
            <div class="rounded-2xl border border-white/10 bg-white/5 px-4 py-3">
              <p class="text-xs text-white/60">Results</p>
              <p class="text-lg font-bold">{{ filteredCourses.length }}</p>
            </div>
            <div class="rounded-2xl border border-white/10 bg-white/5 px-4 py-3">
              <p class="text-xs text-white/60">Categories</p>
              <p class="text-lg font-bold">{{ categories.length }}</p>
            </div>
            <div class="rounded-2xl border border-white/10 bg-white/5 px-4 py-3">
              <p class="text-xs text-white/60">Levels</p>
              <p class="text-lg font-bold">{{ levels.length }}</p>
            </div>
          </div>

          <!-- Active chips -->
          <div v-if="activeChips.length" class="mt-6 flex flex-wrap gap-2">
            <button
              v-for="chip in activeChips"
              :key="chip.key + chip.label"
              type="button"
              class="group inline-flex items-center gap-2 rounded-full px-4 py-2 text-sm
                     border border-white/10 bg-white/5 hover:bg-white/10
                     transition-all duration-200"
              @click="chip.onRemove()"
            >
              <span class="h-2 w-2 rounded-full bg-pink-400 group-hover:scale-125 transition"></span>
              <span class="text-white/90">{{ chip.label }}</span>
              <span class="text-white/50 group-hover:text-white/80">✕</span>
            </button>

            <UButton
              size="xs"
              color="gray"
              variant="soft"
              class="rounded-full border border-white/10 bg-white/5 hover:bg-white/10"
              @click="resetFilters"
            >
              ล้างทั้งหมด
            </UButton>
          </div>
        </div>
      </div>
    </section>

    <!-- Body -->
    <section class="bg-black py-10">
      <div class="max-w-7xl mx-auto px-6">
        <ClientOnly>
          <div class="grid grid-cols-1 lg:grid-cols-4 gap-6 items-start">
            <!-- Sidebar Filters -->
            <aside
              class="rounded-3xl border border-white/10 bg-white/5 backdrop-blur-xl
                     shadow-[0_10px_40px_-25px_rgba(0,0,0,0.8)]
                     lg:sticky lg:top-24 lg:col-span-1 lg:self-start overflow-hidden"
            >
              <div class="p-5 border-b border-white/10">
                <div class="flex items-center justify-between">
                  <div class="flex items-center gap-2">
                    <span class="inline-flex h-9 w-9 items-center justify-center rounded-2xl border border-white/10 bg-white/5">
                      ⚙️
                    </span>
                    <div>
                      <h2 class="font-semibold text-white leading-tight">Filters</h2>
                      <p class="text-xs text-white/50">หมวดหมู่ • ระดับ • ราคา</p>
                    </div>
                  </div>
                  <UButton
                    size="xs"
                    color="gray"
                    variant="soft"
                    class="rounded-full border border-white/10 bg-white/5 hover:bg-white/10"
                    @click="resetFilters"
                  >
                    รีเซ็ต
                  </UButton>
                </div>
              </div>

              <div class="p-5">
                <!-- Category -->
                <h3 class="font-semibold text-white mb-3 flex items-center gap-2">
                  🏷️ <span>หมวดหมู่</span>
                </h3>
                <div class="space-y-2 mb-6">
                  <UCheckbox
                    v-for="cat in categories"
                    :key="cat"
                    :label="cat"
                    :model-value="selectedCategories.includes(cat)"
                    @update:model-value="toggleCategory(cat)"
                    :ui="{ label: 'text-white/85' }"
                  />
                </div>

                <UDivider class="my-5" />

                <!-- Level -->
                <h3 class="font-semibold text-white mb-3 flex items-center gap-2">
                  📈 <span>ระดับ</span>
                </h3>
                <div class="space-y-2 mb-6">
                  <UCheckbox
                    v-for="lv in levels"
                    :key="lv"
                    :label="lv"
                    :model-value="selectedLevels.includes(lv)"
                    @update:model-value="toggleLevel(lv)"
                    :ui="{ label: 'text-white/85' }"
                  />
                </div>

                <UDivider class="my-5" />

                <!-- Price -->
                <h3 class="font-semibold text-white mb-3 flex items-center gap-2">
                  💎 <span>ราคา</span>
                </h3>
                <div class="space-y-3">
                  <div class="grid grid-cols-2 gap-2">
                    <UInput
                      v-model.number="minPrice"
                      type="number"
                      placeholder="ต่ำสุด"
                      :ui="{ base: 'bg-white/10 text-white placeholder:text-white/40 border border-white/15 rounded-2xl' }"
                    />
                    <UInput
                      v-model.number="maxPrice"
                      type="number"
                      placeholder="สูงสุด"
                      :ui="{ base: 'bg-white/10 text-white placeholder:text-white/40 border border-white/15 rounded-2xl' }"
                    />
                  </div>

                  <UButton
                    block
                    color="warning"
                    variant="solid"
                    class="rounded-2xl shadow-lg shadow-pink-500/10"
                    @click="applyPrice"
                  >
                    ใช้ช่วงราคา
                  </UButton>

                  <p class="text-xs text-white/45">
                    * ตั้งช่วงราคาเพื่อคัดกรองคอร์ส
                  </p>

                  <p v-if="priceHint" class="text-xs text-pink-200/90">
                    {{ priceHint }}
                  </p>
                </div>
              </div>
            </aside>

            <!-- Courses -->
            <main class="lg:col-span-3">
              <div class="flex items-end justify-between gap-6 mb-6">
                <div>
                  <h2 class="text-2xl font-bold">Courses</h2>
                  <p class="text-sm text-white/70 mt-1">
                    พบ {{ filteredCourses.length }} คอร์ส • หน้า {{ page }} / {{ totalPages }}
                  </p>
                </div>

                <div class="hidden md:flex items-center gap-2">
                  <button
                    class="rounded-xl border border-white/10 bg-white/5 px-4 py-2 text-sm hover:bg-white/10 transition"
                    @click="sortBy='popular'"
                  >
                    Popular
                  </button>
                  <button
                    class="rounded-xl border border-white/10 bg-white/5 px-4 py-2 text-sm hover:bg-white/10 transition"
                    @click="sortBy='price_asc'"
                  >
                    Price ↑
                  </button>
                  <button
                    class="rounded-xl border border-white/10 bg-white/5 px-4 py-2 text-sm hover:bg-white/10 transition"
                    @click="sortBy='price_desc'"
                  >
                    Price ↓
                  </button>
                </div>
              </div>

              <div v-if="paginatedCourses.length" class="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
                <NuxtLink
                  v-for="courseItem in paginatedCourses"
                  :key="courseItem.id"
                  :to="`/courses/${courseItem.id}`"
                  class="group"
                >
                  <div
                    class="relative overflow-hidden rounded-3xl border border-white/10 bg-white/5
                           shadow-[0_10px_40px_-20px_rgba(0,0,0,0.7)]
                           transition-all duration-300 hover:-translate-y-1 hover:bg-white/10"
                  >
                    <div class="pointer-events-none absolute -top-16 -left-16 h-44 w-44 rounded-full bg-pink-500/0 blur-2xl transition group-hover:bg-pink-500/20"></div>

                    <CourseCard :course="courseItem" />
                  </div>
                </NuxtLink>
              </div>

              <div v-else class="rounded-3xl border border-white/10 bg-white/5 p-10 text-center">
                <div class="text-3xl mb-3">😢</div>
                <p class="text-white/80">ไม่พบคอร์สที่ตรงกับเงื่อนไข</p>
                <div class="mt-5">
                  <UButton
                    color="gray"
                    variant="soft"
                    class="rounded-2xl border border-white/10 bg-white/5 hover:bg-white/10"
                    @click="resetFilters"
                  >
                    ล้างตัวกรอง
                  </UButton>
                </div>
              </div>

              <div class="flex justify-center mt-10" v-if="filteredCourses.length > pageSize">
                <!-- ✅ Nuxt UI style: page-count = items per page, total = total items -->
                <UPagination
                  v-model="page"
                  :page-count="pageSize"
                  :total="filteredCourses.length"
                />
              </div>
            </main>
          </div>
        </ClientOnly>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import CourseCard from '@/components/CourseCard.vue'

type Course = {
  id: number
  title: string
  description: string
  image: string
  price: number
  category: string
  level: string
  rating: number
  lessons: number
  duration: number
}

const search = ref('')
const sortBy = ref<'popular' | 'price_asc' | 'price_desc'>('popular')
const page = ref(1)
const pageSize = 9

const selectedCategories = ref<string[]>([])
const selectedLevels = ref<string[]>([])

const minPrice = ref<number | null>(null)
const maxPrice = ref<number | null>(null)
const priceHint = ref<string>('')

const sortOptions = [
  { label: 'ยอดนิยม', value: 'popular' },
  { label: 'ราคาถูก → แพง', value: 'price_asc' },
  { label: 'ราคาแพง → ถูก', value: 'price_desc' }
]

// ✅ เติม field ให้ครบ: category / rating / lessons / duration
const courses = ref<Course[]>([
  {
    id: 1,
    title: 'English for Communication',
    description: 'Improve your speaking and listening skills for daily communication.',
    category: 'Speaking',
    level: 'Beginner',
    lessons: 12,
    rating: 4.8,
    duration: 20,
    price: 999,
    image: 'https://i.ytimg.com/vi/auBbCFDcFXI/hq720.jpg?sqp=-oaymwEhCK4FEIIDSFryq4qpAxMIARUAAAAAGAElAADIQj0AgKJD&rs=AOn4CLCZOeGm_-4BoZNH1WlIJivg3MZf0Q'
  },
  {
    id: 2,
    title: 'Business English',
    description: 'Learn professional English for meetings, emails, and presentations.',
    category: 'Business English',
    level: 'Intermediate',
    lessons: 18,
    rating: 4.6,
    duration: 30,
    price: 1499,
    image: 'https://i.ytimg.com/vi/e7n2K5gR-rk/maxresdefault.jpg'
  },
  {
    id: 3,
    title: 'English for Job Interviews',
    description: 'Prepare for job interviews and build confidence in English.',
    category: 'Business English',
    level: 'Advanced',
    lessons: 10,
    rating: 4.7,
    duration: 15,
    price: 1299,
    image: 'https://i.ytimg.com/vi/JEJlzFftb44/maxresdefault.jpg'
  },
  {
    id: 4,
    title: 'English for Travel',
    description: 'Useful English phrases for traveling: airports, hotels, restaurants, and daily conversations.',
    category: 'Listening',
    level: 'Beginner',
    lessons: 14,
    rating: 4.5,
    duration: 25,
    price: 899,
    image: 'https://i.ytimg.com/vi/1lJQlXvFVXI/maxresdefault.jpg'
  },
  {
    id: 5,
    title: 'Grammar Essentials',
    description: 'Master key grammar rules with clear examples and practice.',
    category: 'Grammar',
    level: 'Beginner',
    lessons: 22,
    rating: 4.4,
    duration: 28,
    price: 799,
    image: 'https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?q=80&w=1200&auto=format&fit=crop'
  },
  {
    id: 6,
    title: 'Listening Boost: Real Conversations',
    description: 'Train your ears with real-world dialogues and shadowing practice.',
    category: 'Listening',
    level: 'Intermediate',
    lessons: 16,
    rating: 4.3,
    duration: 24,
    price: 1099,
    image: 'https://images.unsplash.com/photo-1522202176988-66273c2fd55f?q=80&w=1200&auto=format&fit=crop'
  },
  {
    id: 7,
    title: 'TOEIC Quick Prep',
    description: 'Strategies + practice sets to improve your TOEIC score fast.',
    category: 'TOEIC / IELTS',
    level: 'Intermediate',
    lessons: 20,
    rating: 4.6,
    duration: 35,
    price: 1599,
    image: 'https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?q=80&w=1200&auto=format&fit=crop'
  },
  {
    id: 8,
    title: 'IELTS Speaking Masterclass',
    description: 'Band-score strategies for IELTS speaking + model answers.',
    category: 'TOEIC / IELTS',
    level: 'Advanced',
    lessons: 12,
    rating: 4.7,
    duration: 30,
    price: 1899,
    image: 'https://images.unsplash.com/photo-1523240795612-9a054b0db644?q=80&w=1200&auto=format&fit=crop'
  },
  {
    id: 9,
    title: 'AI Tools for Study',
    description: 'Use AI tools to summarize, practice, and build learning plans.',
    category: 'AI Tools',
    level: 'Beginner',
    lessons: 8,
    rating: 4.2,
    duration: 12,
    price: 599,
    image: 'https://images.unsplash.com/photo-1677442136019-21780ecad995?q=80&w=1200&auto=format&fit=crop'
  }
])

// ✅ ทำ categories/levels จากข้อมูลจริง เพื่อไม่ mismatch
const categories = computed(() => {
  return [...new Set(courses.value.map(c => c.category))].sort()
})
const levels = computed(() => {
  const order = ['Beginner', 'Intermediate', 'Advanced']
  const list = [...new Set(courses.value.map(c => c.level))]
  return list.sort((a, b) => order.indexOf(a) - order.indexOf(b))
})

function toggleCategory(cat: string) {
  if (selectedCategories.value.includes(cat)) {
    selectedCategories.value = selectedCategories.value.filter(c => c !== cat)
  } else {
    selectedCategories.value.push(cat)
  }
  page.value = 1
}

function toggleLevel(lv: string) {
  if (selectedLevels.value.includes(lv)) {
    selectedLevels.value = selectedLevels.value.filter(l => l !== lv)
  } else {
    selectedLevels.value.push(lv)
  }
  page.value = 1
}

function resetFilters() {
  selectedCategories.value = []
  selectedLevels.value = []
  minPrice.value = null
  maxPrice.value = null
  search.value = ''
  sortBy.value = 'popular'
  page.value = 1
  priceHint.value = ''
}

// ✅ validation ช่วงราคา: กันติดลบ + สลับ min/max ถ้าพิมพ์กลับ
function applyPrice() {
  priceHint.value = ''

  const min = minPrice.value
  const max = maxPrice.value

  if (min != null && min < 0) minPrice.value = 0
  if (max != null && max < 0) maxPrice.value = 0

  if (minPrice.value != null && maxPrice.value != null && minPrice.value > maxPrice.value) {
    const tmp = minPrice.value
    minPrice.value = maxPrice.value
    maxPrice.value = tmp
    priceHint.value = 'สลับช่วงราคาให้แล้ว (ต่ำสุด/สูงสุด)'
  }

  page.value = 1
}

const filteredCourses = computed(() => {
  let list = [...courses.value]

  if (search.value.trim()) {
    const q = search.value.toLowerCase()
    list = list.filter(c => (c.title + ' ' + c.description).toLowerCase().includes(q))
  }

  if (selectedCategories.value.length) {
    list = list.filter(c => selectedCategories.value.includes(c.category))
  }

  if (selectedLevels.value.length) {
    list = list.filter(c => selectedLevels.value.includes(c.level))
  }

  if (minPrice.value !== null) list = list.filter(c => c.price >= minPrice.value!)
  if (maxPrice.value !== null) list = list.filter(c => c.price <= maxPrice.value!)

  if (sortBy.value === 'price_asc') list.sort((a, b) => a.price - b.price)
  if (sortBy.value === 'price_desc') list.sort((a, b) => b.price - a.price)
  if (sortBy.value === 'popular') list.sort((a, b) => (b.rating || 0) - (a.rating || 0))

  return list
})

const paginatedCourses = computed(() => {
  const start = (page.value - 1) * pageSize
  return filteredCourses.value.slice(start, start + pageSize)
})

const totalPages = computed(() => Math.max(1, Math.ceil(filteredCourses.value.length / pageSize)))

const activeChips = computed(() => {
  const chips: { key: string; label: string; onRemove: () => void }[] = []

  selectedCategories.value.forEach(cat => {
    chips.push({ key: 'cat', label: cat, onRemove: () => toggleCategory(cat) })
  })

  selectedLevels.value.forEach(lv => {
    chips.push({ key: 'lv', label: lv, onRemove: () => toggleLevel(lv) })
  })

  if (minPrice.value !== null) {
    chips.push({
      key: 'min',
      label: `ราคา ≥ ${minPrice.value}`,
      onRemove: () => { minPrice.value = null; page.value = 1 }
    })
  }
  if (maxPrice.value !== null) {
    chips.push({
      key: 'max',
      label: `ราคา ≤ ${maxPrice.value}`,
      onRemove: () => { maxPrice.value = null; page.value = 1 }
    })
  }

  if (search.value.trim()) {
    chips.push({
      key: 'q',
      label: `ค้นหา: ${search.value.trim()}`,
      onRemove: () => { search.value = ''; page.value = 1 }
    })
  }

  // (optional) chip สำหรับ sort
  chips.push({
    key: 'sort',
    label:
      sortBy.value === 'popular'
        ? 'เรียง: ยอดนิยม'
        : sortBy.value === 'price_asc'
          ? 'เรียง: ราคาถูก→แพง'
          : 'เรียง: ราคาแพง→ถูก',
    onRemove: () => { sortBy.value = 'popular'; page.value = 1 }
  })

  return chips
})
</script>
