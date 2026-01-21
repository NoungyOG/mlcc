<template>
  <UFooter
    class="relative bg-black text-white border-t border-white/10 overflow-hidden"
  >
    <!-- glow background -->
    <div class="pointer-events-none absolute -top-24 -left-24 h-72 w-72 rounded-full bg-pink-500/15 blur-3xl"></div>
    <div class="pointer-events-none absolute -bottom-24 -right-24 h-72 w-72 rounded-full bg-purple-500/10 blur-3xl"></div>

    <!-- glass layer -->
    <div class="absolute inset-0 bg-white/5 backdrop-blur-xl"></div>

    <div class="relative w-full max-w-7xl mx-auto px-6 py-6">
      <div class="flex flex-col md:flex-row items-center justify-between gap-4">
        <!-- Left -->
        <div class="flex items-center gap-3">
          <div class="h-9 w-9 rounded-2xl border border-white/10 bg-white/5 flex items-center justify-center font-extrabold">
            L
          </div>
          <div>
            <p class="text-sm font-semibold leading-tight">LernC</p>
            <p class="text-xs text-white/50 leading-tight">
              © {{ new Date().getFullYear() }} loeitech.ac.th
            </p>
          </div>
        </div>

        <!-- Center Menu -->
        <UNavigationMenu
          :items="items"
          variant="link"
          class="text-white/70"
          :ui="{
            link: 'text-white/60 hover:text-pink-300 transition font-medium'
          }"
        />

        <!-- Right -->
        <div class="flex items-center gap-2">
          <UButton
            icon="i-simple-icons-discord"
            variant="soft"
            color="gray"
            class="rounded-2xl border border-white/10 bg-white/5 hover:bg-white/10 text-white"
            to="https://go.nuxt.com/discord"
            target="_blank"
            aria-label="Discord"
          />
          <UButton
            icon="i-simple-icons-x"
            variant="soft"
            color="gray"
            class="rounded-2xl border border-white/10 bg-white/5 hover:bg-white/10 text-white"
            to="https://go.nuxt.com/x"
            target="_blank"
            aria-label="X"
          />
          <UButton
            icon="i-simple-icons-github"
            variant="soft"
            color="gray"
            class="rounded-2xl border border-white/10 bg-white/5 hover:bg-white/10 text-white"
            to="https://github.com/nuxt/nuxt"
            target="_blank"
            aria-label="GitHub"
          />
        </div>
      </div>

      <!-- Bottom line -->
      <div class="mt-5 border-t border-white/10 pt-4 flex flex-col md:flex-row items-center justify-between gap-3">
        <p class="text-xs text-white/40">
          Built with Nuxt UI Pro • Premium Learning Platform
        </p>

        <div class="flex gap-4 text-xs text-white/50">
          <a class="hover:text-pink-300 transition" href="#">Privacy</a>
          <a class="hover:text-pink-300 transition" href="#">Terms</a>
          <a class="hover:text-pink-300 transition" href="#">Contact</a>
        </div>
      </div>
    </div>
  </UFooter>
</template>

<script setup lang="ts">
import type { NavigationMenuItem } from '@nuxt/ui'

const items: NavigationMenuItem[] = [
  {
    label: 'Figma Kit',
    to: 'https://go.nuxt.com/figma-ui',
    target: '_blank'
  },
  {
    label: 'Playground',
    to: 'https://stackblitz.com/edit/nuxt-ui',
    target: '_blank'
  },
  {
    label: 'Releases',
    to: 'https://github.com/nuxt/ui/releases',
    target: '_blank'
  }
]
</script>
