<template>
  <div class="min-h-screen bg-black text-white">
    <div class="max-w-5xl mx-auto px-6 py-10">
      <div v-if="order" class="rounded-3xl border border-white/10 bg-white/5 p-8">
        <div class="flex items-start justify-between gap-6">
          <div>
            <p class="text-white/60 text-sm">Invoice</p>
            <h1 class="text-3xl font-extrabold mt-1">ใบเสร็จรับเงิน</h1>
            <p class="text-white/60 mt-2">Order: <span class="font-bold text-white/80">{{ order.id }}</span></p>
          </div>
          <div class="text-right">
            <p class="text-white/60 text-sm">Status</p>
            <p class="font-extrabold" :class="order.status==='paid' ? 'text-emerald-300' : 'text-yellow-300'">
              {{ order.status }}
            </p>
          </div>
        </div>

        <div class="line"></div>

        <div class="grid md:grid-cols-2 gap-6">
          <div>
            <p class="font-extrabold mb-2">ผู้ซื้อ</p>
            <p class="text-white/75">{{ order.buyer.name }}</p>
            <p class="text-white/60 text-sm">{{ order.buyer.email }}</p>
            <p class="text-white/60 text-sm">{{ order.buyer.phone }}</p>
          </div>

          <div>
            <p class="font-extrabold mb-2">สรุปยอด</p>
            <div class="row"><span class="text-white/60">Subtotal</span><span class="font-bold">฿{{ fmt(order.subtotal) }}</span></div>
            <div class="row"><span class="text-white/60">Discount</span><span class="font-bold text-emerald-300">-฿{{ fmt(order.discount) }}</span></div>
            <div class="row"><span class="text-white/60">Fee</span><span class="font-bold">฿{{ fmt(order.fee) }}</span></div>
            <div class="row text-lg mt3"><span class="font-extrabold">Total</span><span class="font-extrabold text-pink-300">฿{{ fmt(order.total) }}</span></div>
          </div>
        </div>

        <div class="line"></div>

        <p class="font-extrabold mb-3">รายการ</p>
        <div class="space-y-2">
          <div v-for="it in order.items" :key="it.id" class="item">
            <span class="text-white/80">{{ it.title }} × {{ it.qty }}</span>
            <span class="font-bold">฿{{ fmt(it.price * it.qty) }}</span>
          </div>
        </div>

        <div class="mt-8 flex flex-wrap gap-3">
          <button class="btn" @click="print">พิมพ์ใบเสร็จ</button>
          <NuxtLink to="/courses" class="btn-ghost">ไปเลือกคอร์สเพิ่ม</NuxtLink>
        </div>
      </div>

      <div v-else class="text-white/70">ไม่พบใบเสร็จ</div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
const route = useRoute()
const order = ref(null)

onMounted(() => {
  const id = String(route.params.orderId)
  const raw = localStorage.getItem(`order_${id}`)
  order.value = raw ? JSON.parse(raw) : null
})

const fmt = (n) => new Intl.NumberFormat('th-TH').format(n)
const print = () => window.print()
</script>

<style scoped>
.line{ height:1px; background: rgba(255,255,255,0.10); margin: 18px 0; }
.row{ display:flex; justify-content:space-between; }
.item{
  display:flex; justify-content:space-between;
  padding: 10px 12px;
  border-radius: 14px;
  border: 1px solid rgba(255,255,255,0.10);
  background: rgba(0,0,0,0.20);
}
.mt3{ margin-top: 12px; }
.btn{
  padding:12px 16px; border-radius:16px; font-weight: 900; color:white;
  background: linear-gradient(90deg, #ec4899, #a855f7, #38bdf8);
}
.btn-ghost{
  padding:12px 16px; border-radius:16px; font-weight: 900;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.12);
  color: rgba(234,240,255,0.92);
}
</style>
