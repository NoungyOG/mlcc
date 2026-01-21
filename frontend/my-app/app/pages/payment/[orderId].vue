<template>
  <div class="min-h-screen bg-black text-white">
    <div class="max-w-5xl mx-auto px-6 py-10">
      <NuxtLink to="/cart" class="text-white/70 hover:text-pink-200 font-semibold">← กลับตะกร้า</NuxtLink>

      <div v-if="order" class="mt-6 grid gap-6 lg:grid-cols-12">
        <section class="lg:col-span-7 rounded-3xl border border-white/10 bg-white/5 p-6">
          <h1 class="text-2xl font-extrabold">Payment</h1>
          <p class="text-white/60 mt-1">Order: <span class="font-bold text-white/80">{{ order.id }}</span></p>

          <div class="mt-6 rounded-2xl border border-white/10 bg-black/20 p-5">
            <p class="font-extrabold">วิธีชำระเงิน: {{ methodLabel }}</p>

            <div v-if="order.method === 'qr'" class="mt-4">
              <div class="qrbox">
                <p class="text-sm text-white/70">QR (demo)</p>
                <div class="qr"></div>
              </div>
              <p class="text-xs text-white/60 mt-3">*เชื่อม PromptPay จริงทีหลังได้</p>
            </div>

            <div v-else-if="order.method === 'card'" class="mt-4 space-y-3">
              <input class="in" placeholder="Card number (demo)" />
              <div class="grid grid-cols-2 gap-3">
                <input class="in" placeholder="MM/YY" />
                <input class="in" placeholder="CVC" />
              </div>
              <p class="text-xs text-white/60">*นี่เป็น demo UI ยังไม่ตัดเงินจริง</p>
            </div>

            <div v-else class="mt-4">
              <p class="text-white/70">โอนเข้าบัญชี: 123-4-56789-0 (demo)</p>
              <input class="in mt3" placeholder="แนบสลิป (demo) ใส่ลิงก์/ชื่อไฟล์" />
            </div>
          </div>

          <button class="btn mt6" :disabled="order.status==='paid'" @click="markPaid">
            {{ order.status === 'paid' ? 'ชำระแล้ว ✅' : 'ยืนยันชำระเงิน (demo) →' }}
          </button>

          <p class="text-xs text-white/60 mt-3">
            ต่อจริง: ให้ backend รับ callback จาก payment gateway แล้วค่อยเปลี่ยนสถานะเป็น paid
          </p>
        </section>

        <aside class="lg:col-span-5 rounded-3xl border border-white/10 bg-white/5 p-6 h-fit lg:sticky lg:top-6">
          <h2 class="font-extrabold">ยอดสุทธิ</h2>
          <p class="text-3xl font-extrabold text-pink-300 mt-2">฿{{ fmt(order.total) }}</p>
          <p class="text-white/60 text-sm mt-2">สถานะ: <span class="font-bold">{{ order.status }}</span></p>
        </aside>
      </div>

      <div v-else class="mt-10 text-white/70">ไม่พบออเดอร์</div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'

const route = useRoute()
const order = ref(null)

onMounted(() => {
  const id = String(route.params.orderId)
  const raw = localStorage.getItem(`order_${id}`)
  order.value = raw ? JSON.parse(raw) : null
})

const fmt = (n) => new Intl.NumberFormat('th-TH').format(n)

const methodLabel = computed(() => {
  if (!order.value) return ''
  return order.value.method === 'qr' ? 'QR PromptPay' : order.value.method === 'card' ? 'Card' : 'Bank Transfer'
})

const markPaid = async () => {
  if (!order.value) return
  order.value.status = 'paid'
  localStorage.setItem(`order_${order.value.id}`, JSON.stringify(order.value))

  // ✅ เคลียร์ตะกร้าเมื่อจ่ายสำเร็จ (เหมือนเว็บจริง)
  localStorage.removeItem('cart_items')
  localStorage.removeItem('cart_coupon')

  await navigateTo(`/receipt/${order.value.id}`)
}
</script>

<style scoped>
.in{
  width:100%; padding:12px 14px; border-radius:14px;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.12);
  color: white;
}
.mt3{ margin-top: 12px; }
.mt6{ margin-top: 24px; }
.btn{
  width:100%; padding:12px 16px; border-radius:16px;
  font-weight: 900; color: white;
  background: linear-gradient(90deg, #ec4899, #a855f7, #38bdf8);
}
.qrbox{ border:1px solid rgba(255,255,255,0.10); border-radius:18px; padding:14px; }
.qr{
  margin-top:10px;
  height: 220px;
  border-radius: 16px;
  background:
    linear-gradient(90deg, rgba(255,255,255,0.10), rgba(255,255,255,0.03)),
    repeating-linear-gradient(0deg, rgba(255,255,255,0.10) 0 8px, transparent 8px 16px);
}
</style>
