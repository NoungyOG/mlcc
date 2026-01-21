<template>
  <div class="min-h-screen bg-black text-white">
    <!-- Background glow -->
    <div class="pointer-events-none fixed inset-0 overflow-hidden">
      <div class="absolute -top-40 -left-40 h-[520px] w-[520px] rounded-full bg-pink-500/25 blur-3xl"></div>
      <div class="absolute -bottom-40 -right-40 h-[520px] w-[520px] rounded-full bg-purple-500/20 blur-3xl"></div>
      <div class="absolute left-1/2 top-1/2 h-[680px] w-[680px] -translate-x-1/2 -translate-y-1/2 rounded-full bg-cyan-500/10 blur-3xl"></div>
    </div>

    <div class="relative max-w-7xl mx-auto px-6 py-14">

      <!-- Heading -->
      <div class="max-w-3xl">
        <p
          class="inline-flex items-center gap-2 rounded-full
                 border border-white/10 bg-white/5 px-4 py-2 text-xs font-semibold text-white/80
                 backdrop-blur-xl shadow-sm"
        >
          ✨ English Courses
        </p>

        <h1 class="mt-6 text-3xl md:text-4xl font-extrabold tracking-tight">
          Online English Courses – Learn Anytime, Anywhere
        </h1>

        <p class="mt-4 text-base md:text-lg text-white/70 leading-relaxed">
          These English courses are designed to develop language skills through well-structured instruction,
          helping learners communicate effectively and build confidence in using English in real-life situations.
        </p>
      </div>

      <!-- Divider -->
      <div class="mt-10 h-[1px] w-full bg-gradient-to-r from-transparent via-white/15 to-transparent"></div>

      <!-- Course Cards -->
      <div class="mt-10 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-[repeat(auto-fill,minmax(260px,1fr))] gap-6">
        <CourseCard
          v-for="course in courses"
          :key="course.id"
          :course="course"
        />
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import CourseCard from '@/components/CourseCard.vue'

const courses = ref([
  {
    id: 1,
    title: 'English for Communication',
    description: 'Improve your speaking and listening skills for daily communication.',
    level: 'Beginner',
    duration: 20,
    price: 999,
    image: 'https://i.ytimg.com/vi/auBbCFDcFXI/hq720.jpg?sqp=-oaymwEhCK4FEIIDSFryq4qpAxMIARUAAAAAGAElAADIQj0AgKJD&rs=AOn4CLCZOeGm_-4BoZNH1WlIJivg3MZf0Q'
  },
  {
    id: 2,
    title: 'Business English',
    description: 'Learn professional English for meetings, emails, and presentations.',
    level: 'Intermediate',
    duration: 30,
    price: 1499,
    image: 'https://i.ytimg.com/vi/e7n2K5gR-rk/maxresdefault.jpg'
  },
  {
    id: 3,
    title: 'English for Job Interviews',
    description: 'Prepare for job interviews and build confidence in English.',
    level: 'Advanced',
    duration: 15,
    price: 1299,
    image: 'https://i.ytimg.com/vi/JEJlzFftb44/maxresdefault.jpg'
  },
  {
    id: 4,
    title: 'English for Travel',
    description: 'English for Travel helps you learn useful English phrases for traveling, including airports, hotels, restaurants, and daily conversations.',
    level: 'Advanced',
    duration: 15,
    price: 1299,
    image: 'https://i.ytimg.com/vi/1lJQlXvFVXI/maxresdefault.jpg'
  }
])
</script>
