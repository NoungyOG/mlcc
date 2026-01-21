<template>
  <div class="min-h-screen bg-black text-white">
    <div class="max-w-6xl mx-auto px-6 py-10">
      <h1 class="text-3xl font-extrabold">Checkout</h1>
      <p class="text-white/60 mt-2">กรอกข้อมูล + เลือกวิธีชำระเงิน</p>

      <div class="mt-8 grid grid-cols-1 lg:grid-cols-12 gap-6">
        <!-- form -->
        <section class="lg:col-span-7 rounded-3xl border border-white/10 bg-white/5 p-6">
          <h2 class="font-extrabold text-lg">ข้อมูลผู้ซื้อ</h2>

          <div class="mt-4 grid grid-cols-1 md:grid-cols-2 gap-4">
            <input v-model="form.name" class="in" placeholder="ชื่อ-นามสกุล" />
            <input v-model="form.email" class="in" placeholder="อีเมล" />
            <input v-model="form.phone" class="in" placeholder="เบอร์โทร" />
            <input v-model="form.note" class="in" placeholder="หมายเหตุ (ไม่บังคับ)" />
          </div>

          <h2 class="mt-8 font-extrabold text-lg">วิธีชำระเงิน</h2>
          <div class="mt-4 grid gap-3">
            <label class="pay" :class="{ active: method==='qr' }">
              <input type="radio" value="qr" v-model="method" />
              <div>
                <p class="font-bold">QR PromptPay</p>
                <p class="text-white/60 text-sm">สแกนจ่ายได้ทันที</p>
              </div>
            </label>

            <label class="pay" :class="{ active: method==='card' }">
              <input type="radio" value="card" v-model="method" />
              <div>
                <p class="font-bold">บัตรเครดิต/เดบิต</p>
                <p class="text-white/60 text-sm">Visa / MasterCard (demo)</p>
              </div>
            </label>

            <label class="pay" :class="{ active: method==='bank' }">
              <input type="radio" value="bank" v-model="method" />
              <div>
                <p class="font-bold">โอนเงิน</p>
                <p class="text-white/60 text-sm">แนบสลิปในหน้า Payment (demo)</p>
              </div>
            </label>
          </div>

          <button class="btn mt-8" :disabled="!canSubmit" @click="createOrder">
            ดำเนินการชำระเงิน →
          </button>

          <p v-if="error" class="text-red-300 text-sm mt-3 font-semibold">{{ error }}</p>
        </section>

        <!-- summary -->
        <aside class="lg:col-span-5 rounded-3xl border border-white/10 bg-white/5 p-6 lg:sticky lg:top-6 h-fit">
          <h2 class="font-extrabold text-lg">สรุปคำสั่งซื้อ</h2>

          <div class="mt-4 space-y-3">
            <div v-for="it in items" :key="it.id" class="row">
              <span class="text-white/75">{{ it.title }} × {{ it.qty }}</span>
              <span class="font-bold">฿{{ fmt((it.price || 0) * (it.qty || 1)) }}</span>
            </div>
          </div>

          <div class="line"></div>

          <div class="row"><span class="text-white/60">Subtotal</span><span class="font-bold">฿{{ fmt(subtotal) }}</span></div>
          <div class="row"><span class="text-white/60">Discount</span><span class="font-bold text-emerald-300">-฿{{ fmt(discount) }}</span></div>
          <div class="row"><span class="text-white/60">Fee</span><span class="font-bold">฿{{ fmt(fee) }}</span></div>

          <div class="line"></div>

          <div class="row text-lg">
            <span class="font-extrabold">Total</span>
            <span class="font-extrabold text-pink-300">฿{{ fmt(total) }}</span>
          </div>

          <p v-if="coupon?.code" class="text-xs text-white/60 mt-3">
            Coupon: <span class="font-bold text-white/80">{{ coupon.code }}</span>
          </p>
        </aside>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'

const cart = useCart()

// ✅ ใช้ของจาก useCart() โดยตรง (ไม่อ่าน cart_items แล้ว)
const items = computed(() => cart.items.value || [])

// coupon เก็บใน localStorage (เหมือนหน้า cart ที่ผมให้)
const coupon = ref(null)

const form = ref({ name: '', email: '', phone: '', note: '' })
const method = ref('qr')
const error = ref('')

onMounted(() => {
  // โหลด coupon
  try {
    coupon.value = JSON.parse(localStorage.getItem('cart_coupon') || 'null')
  } catch {
    coupon.value = null
  }

  // ถ้าไม่มีของในตะกร้า -> กลับ cart
  if (!items.value.length) {
    navigateTo('/cart')
  }
})

const subtotal = computed(() =>
  items.value.reduce((s, it) => s + (it.price || 0) * (it.qty || 1), 0)
)

const discount = computed(() => {
  if (!coupon.value) return 0
  if (coupon.value.type === 'percent') return Math.floor(subtotal.value * (coupon.value.value / 100))
  if (coupon.value.type === 'amount') return Math.min(subtotal.value, coupon.value.value)
  return 0
})

const fee = computed(() => (items.value.length ? 25 : 0))
const total = computed(() => subtotal.value - discount.value + fee.value)

const fmt = (n) => new Intl.NumberFormat('th-TH').format(n || 0)

const canSubmit = computed(() => {
  return !!form.value.name && !!form.value.email && !!form.value.phone && items.value.length
})

const createOrder = async () => {
  error.value = ''
  if (!canSubmit.value) {
    error.value = 'กรอกข้อมูลผู้ซื้อให้ครบก่อน'
    return
  }

  // ✅ demo order
  const orderId = `OD${Date.now()}`
  const order = {
    id: orderId,
    createdAt: new Date().toISOString(),
    buyer: form.value,
    items: items.value,          // ✅ มาจาก useCart()
    coupon: coupon.value,
    method: method.value,
    subtotal: subtotal.value,
    discount: discount.value,
    fee: fee.value,
    total: total.value,
    status: 'pending'
  }

  localStorage.setItem(`order_${orderId}`, JSON.stringify(order))
  localStorage.setItem('latest_order_id', orderId)

  // (optional) เคลียร์ตะกร้าหลังสร้าง order
  // cart.clear?.()

  await navigateTo(`/payment/${orderId}`)
}
</script>

<style scoped>
.in{
  width:100%; padding:12px 14px; border-radius:14px;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.12);
  color: white;
}
.in::placeholder{ color: rgba(255,255,255,0.45); }
.pay{
  display:flex; gap:12px; align-items:flex-start;
  padding:14px; border-radius:18px;
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.10);
  cursor:pointer;
}
.pay:hover{ background: rgba(255,255,255,0.06); }
.pay.active{ border-color: rgba(236,72,153,0.45); box-shadow: 0 18px 60px -48px rgba(236,72,153,0.55); }
.pay input{ margin-top: 4px; accent-color: #ec4899; }
.btn{
  width:100%; padding:12px 16px; border-radius:16px;
  font-weight: 900; color: white;
  background: linear-gradient(90deg, #ec4899, #a855f7, #38bdf8);
}
.btn:disabled{ opacity: .5; cursor:not-allowed; }
.row{ display:flex; justify-content:space-between; gap:12px; }
.line{ height:1px; background: rgba(255,255,255,0.10); margin: 14px 0; }
.mt-8{ margin-top: 2rem; }
</style>
