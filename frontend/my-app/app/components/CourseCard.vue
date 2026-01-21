<template>
  <NuxtLink
    :to="`/courses/${course.id}`"
    class="group relative block w-full max-w-sm h-[380px]
           rounded-3xl overflow-hidden
           border border-white/10 bg-white/[0.06] backdrop-blur-xl
           shadow-[0_18px_60px_-40px_rgba(0,0,0,0.85)]
           transition-all duration-300
           hover:-translate-y-1 hover:border-white/20"
  >
    <!-- Glow follow (simple, no JS) -->
    <div
      class="pointer-events-none absolute -inset-24 opacity-0 group-hover:opacity-100 transition-opacity duration-300"
      style="background: radial-gradient(380px circle at 30% 15%, rgba(236,72,153,.25), transparent 55%),
                        radial-gradient(420px circle at 80% 70%, rgba(56,189,248,.18), transparent 60%);"
    />

    <!-- Shine -->
    <div
      class="pointer-events-none absolute -left-1/2 top-0 h-full w-1/2 opacity-0 group-hover:opacity-100
             [transform:skewX(-18deg)_translateX(-40%)]
             bg-gradient-to-r from-transparent via-white/25 to-transparent
             group-hover:animate-[shine_1.1s_ease_forwards]"
    />

    <!-- รูปคอร์ส -->
    <div class="relative h-44 w-full overflow-hidden">
      <img
        :src="course.image"
        alt="course image"
        class="w-full h-full object-cover
               transition-transform duration-500
               group-hover:scale-110"
      />
      <div class="absolute inset-0 bg-gradient-to-t from-black/85 via-black/25 to-transparent" />

      <!-- badge level -->
      <div class="absolute left-4 top-4">
        <span
          class="inline-flex items-center gap-2 rounded-full px-3 py-1 text-xs font-semibold
                 border border-white/15 bg-black/40 text-white/85 backdrop-blur"
        >
          <span class="h-1.5 w-1.5 rounded-full bg-pink-400"></span>
          {{ course.level }}
        </span>
      </div>
    </div>

    <!-- เนื้อหา -->
    <div class="relative p-5 flex flex-col h-[calc(380px-176px)]">
      <h2 class="text-lg font-semibold text-white leading-snug mb-2 line-clamp-2">
        {{ course.title }}
      </h2>

      <p class="text-white/70 text-sm mb-4 line-clamp-2">
        {{ course.description }}
      </p>

      <!-- ระยะเวลา -->
      <div class="flex justify-between items-center text-xs mb-4 text-white/60">
        <span class="inline-flex items-center gap-2">
          ⏱ {{ course.duration }} ชม.
        </span>

        <span class="inline-flex items-center gap-2">
          ⭐ 4.8
        </span>
      </div>

      <!-- ดันราคาไปล่างสุด -->
      <div class="mt-auto flex justify-between items-center">
        <span class="text-emerald-300 font-extrabold text-lg tracking-tight">
          ฿{{ course.price }}
        </span>

        <span
          class="inline-flex items-center gap-2 px-4 py-2 rounded-xl font-semibold text-sm
                 border border-pink-500/40 text-pink-200
                 bg-gradient-to-r from-pink-500/15 to-purple-500/10
                 hover:from-pink-500 hover:to-fuchsia-500 hover:text-white
                 shadow-[0_18px_60px_-45px_rgba(236,72,153,0.8)]
                 transition-all duration-200"
        >
          ดูรายละเอียด
          <span class="text-white/60 group-hover:text-white transition">→</span>
        </span>
      </div>
    </div>
  </NuxtLink>
</template>

<script setup>
defineProps({
  course: {
    type: Object,
    required: true
  }
})
</script>

<style scoped>
@keyframes shine {
  0% { transform: skewX(-18deg) translateX(-60%); }
  100% { transform: skewX(-18deg) translateX(260%); }
}
</style>
