<template>
  <div class="page">
    <!-- accents -->
    <div class="bg-accents" aria-hidden="true">
      <div class="blob b1" />
      <div class="blob b2" />
      <div class="blob b3" />
      <div class="noise" />
    </div>

    <main class="container">
      <!-- Header -->
      <header class="header">
        <div>
          <p class="badge">🛒 Shopping Cart</p>
          <h1 class="title">ตะกร้าสินค้า</h1>
          <p class="desc">ตรวจสอบรายการคอร์ส / สินค้าที่คุณเลือก ก่อนทำการชำระเงิน</p>
        </div>

        <NuxtLink to="/courses" class="btn-ghost">
          ← เพิ่มคอร์สเพิ่ม
        </NuxtLink>
      </header>

      <div class="grid">
        <!-- Left: Items -->
        <section class="fx-card card-panel">
          <div class="panel-head">
            <h2 class="h2">รายการในตะกร้า</h2>
            <p class="muted">{{ items.length }} รายการ</p>
          </div>

          <div v-if="items.length === 0" class="empty">
            <p class="empty-title">ตะกร้าว่าง</p>
            <p class="empty-desc">ยังไม่มีสินค้าในตะกร้า ลองไปเลือกคอร์สก่อนนะ</p>

            <NuxtLink to="/courses" class="btn-primary mt">
              ไปเลือกคอร์ส →
            </NuxtLink>
          </div>

          <div v-else class="list">
            <div
              v-for="it in items"
              :key="it.id"
              class="item fx-card card-item"
            >
              <div class="thumb">
                <img :src="it.image" alt="item" />
              </div>

              <div class="info">
                <p class="name">{{ it.title }}</p>

                <div class="meta">
                  <span v-if="it.tag" class="pill">{{ it.tag }}</span>
                  <span v-if="it.duration" class="muted">⏱ {{ it.duration }} ชม.</span>
                </div>

                <div class="bottom">
                  <p class="price">฿{{ format(it.price) }}</p>

                  <div class="qty">
                    <button class="qty-btn" @click="decQty(it.id)">−</button>
                    <span class="qty-num">{{ it.qty }}</span>
                    <button class="qty-btn" @click="incQty(it.id)">+</button>
                  </div>

                  <button class="remove" @click="removeItem(it.id)">
                    ลบ
                  </button>
                </div>
              </div>
            </div>
          </div>
        </section>

        <!-- Right: Summary -->
        <aside class="fx-card card-summary">
          <h2 class="h2">สรุปคำสั่งซื้อ</h2>

          <div class="line" />

          <div class="row">
            <span class="muted">ราคารวม</span>
            <span class="value">฿{{ format(subtotal) }}</span>
          </div>

          <div class="row">
            <span class="muted">ส่วนลด</span>
            <span class="value text-green">- ฿{{ format(discount) }}</span>
          </div>

          <div class="row">
            <span class="muted">ค่าธรรมเนียม</span>
            <span class="value">฿{{ format(fee) }}</span>
          </div>

          <!-- ✅ Coupon UI -->
          <div class="line" />
          <p class="muted" style="margin-bottom: 8px;">คูปองส่วนลด</p>

          <div class="coupon-row">
            <input
              v-model="couponInput"
              class="coupon-in"
              placeholder="เช่น SAVE10 / OFF100"
              :disabled="items.length === 0"
            />
            <button
              class="btn-coupon"
              @click="applyCoupon"
              :disabled="!couponInput || items.length === 0"
            >
              ใช้
            </button>
          </div>

          <p v-if="couponError" class="coupon-err">{{ couponError }}</p>

          <p v-else-if="coupon?.code" class="coupon-ok">
            ใช้คูปองแล้ว: <b>{{ coupon.code }}</b>
            <button class="coupon-remove" @click="removeCoupon">ลบ</button>
          </p>

          <div class="line" />

          <div class="row total">
            <span>ยอดสุทธิ</span>
            <span>฿{{ format(total) }}</span>
          </div>

          <button
            class="btn-primary w-full mt"
            :disabled="items.length === 0"
            @click="checkout"
          >
            ชำระเงิน →
          </button>

          <p class="hint">
            *นี่เป็นหน้าตัวอย่าง สามารถเชื่อม API + ระบบชำระเงินจริงได้
          </p>
        </aside>
      </div>
    </main>
  </div>
</template>

<script setup>
// ✅ ใช้ useCart() ของคุณ + เพิ่ม coupon (localStorage) แบบไม่แตะ Pinia
import { computed, onMounted, ref } from 'vue'

const cart = useCart()

// items เป็น computed เพื่อให้ template ใช้เหมือนเดิม
const items = computed(() => cart.items.value || [])

// ===== Coupon State =====
const coupon = ref(null) // { code, type: 'percent'|'amount', value }
const couponInput = ref('')
const couponError = ref('')
const COUPON_KEY = 'cart_coupon'

// ✅ ตัวอย่างคูปอง (เปลี่ยนเป็น API ได้ทีหลัง)
const COUPONS = [
  { code: 'SAVE10', type: 'percent', value: 10 }, // ลด 10%
  { code: 'OFF100', type: 'amount', value: 100 }  // ลด 100 บาท
]

onMounted(() => {
  // โหลด coupon ตอนเปิดหน้า
  try {
    coupon.value = JSON.parse(localStorage.getItem(COUPON_KEY) || 'null')
  } catch {
    coupon.value = null
  }
})

// ===== Price =====
const subtotal = computed(() =>
  items.value.reduce((sum, it) => sum + (it.price || 0) * (it.qty || 1), 0)
)

const discount = computed(() => {
  if (!coupon.value) return 0

  if (coupon.value.type === 'percent') {
    return Math.floor(subtotal.value * (coupon.value.value / 100))
  }
  if (coupon.value.type === 'amount') {
    return Math.min(subtotal.value, coupon.value.value)
  }
  return 0
})

const fee = computed(() => (items.value.length ? 25 : 0))
const total = computed(() => subtotal.value - discount.value + fee.value)

const format = (n) => new Intl.NumberFormat('th-TH').format(n || 0)

// ===== Cart Actions (ของคุณ) =====
const incQty = (id) => cart.inc(id)
const decQty = (id) => cart.dec(id)
const removeItem = (id) => {
  cart.remove(id)
  // ถ้าลบจนว่าง ให้ลบคูปองด้วยกันค้าง
  if ((cart.items.value || []).length <= 1) {
    removeCoupon()
  }
}

// ===== Coupon Actions =====
const applyCoupon = () => {
  couponError.value = ''
  const code = (couponInput.value || '').trim().toUpperCase()
  if (!code) return

  const found = COUPONS.find((c) => c.code === code)
  if (!found) {
    coupon.value = null
    localStorage.removeItem(COUPON_KEY)
    couponError.value = 'ไม่พบคูปองนี้'
    return
  }

  coupon.value = { ...found }
  localStorage.setItem(COUPON_KEY, JSON.stringify(coupon.value))
  couponInput.value = ''
}

const removeCoupon = () => {
  coupon.value = null
  couponError.value = ''
  localStorage.removeItem(COUPON_KEY)
}

// ===== Checkout =====
const checkout = async () => {
  if (!items.value.length) return
  await navigateTo('/checkout')
}
</script>

<style scoped>
/* ===== Page (Dark Premium) ===== */
.page{
  position: relative;
  min-height: 100vh;
  overflow: hidden;
  background: #070A12;
  color: #EAF0FF;
}
.container{
  position: relative;
  max-width: 1100px;
  margin: 0 auto;
  padding: 110px 24px 84px;
}

/* ===== background accents ===== */
.bg-accents{ position:absolute; inset:0; pointer-events:none; }
.blob{ position:absolute; border-radius:999px; filter: blur(90px); opacity:.60; }
.b1{ width:560px; height:560px; left:-240px; top:20px;
  background: radial-gradient(circle at 30% 30%, rgba(236,72,153,.55), transparent 62%); }
.b2{ width:560px; height:560px; right:-260px; top:140px;
  background: radial-gradient(circle at 30% 30%, rgba(56,189,248,.45), transparent 62%); }
.b3{ width:720px; height:720px; left:16%; bottom:-440px;
  background: radial-gradient(circle at 30% 30%, rgba(168,85,247,.42), transparent 62%); }
.noise{
  position:absolute; inset:0; opacity:.10; mix-blend-mode: overlay;
  background-image:url('data:image/svg+xml;utf8,<svg xmlns=%22http://www.w3.org/2000/svg%22 width=%22120%22 height=%22120%22><filter id=%22n%22><feTurbulence type=%22fractalNoise%22 baseFrequency=%220.9%22 numOctaves=%222%22 stitchTiles=%22stitch%22/></filter><rect width=%22120%22 height=%22120%22 filter=%22url(%23n)%22 opacity=%220.35%22/></svg>');
}

/* ===== layout ===== */
.header{
  display:flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 16px;
  margin-bottom: 16px;
}
.grid{
  display:grid;
  grid-template-columns: 1fr;
  gap: 16px;
}
@media (min-width: 900px){
  .grid{ grid-template-columns: 1fr 360px; align-items:start; }
}

/* ===== fx card ===== */
.fx-card{
  position: relative;
  overflow: hidden;
  border-radius: 22px;
  background: linear-gradient(135deg, #0B1020 0%, #0A0E1A 60%, #070A12 100%);
  border: 1px solid rgba(255,255,255,0.10);
  box-shadow: 0 18px 60px -45px rgba(0,0,0,0.85);
}

.card-panel{ padding: 18px; }
.card-summary{
  padding: 18px;
  position: sticky;
  top: 92px;
}

.card-item{
  border-radius: 18px;
  padding: 14px;
  background: linear-gradient(135deg, rgba(255,255,255,0.06), rgba(255,255,255,0.02));
}

/* ===== typography ===== */
.badge{
  display:inline-flex; align-items:center; gap:8px;
  font-size:12px; font-weight:900; color:#fff;
  padding:8px 12px; border-radius:999px;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.10);
}
.title{
  margin-top: 10px;
  font-size: 34px;
  font-weight: 950;
  letter-spacing: -0.02em;
}
.desc{ color: rgba(234,240,255,0.72); margin-top: 8px; }
.h2{ font-size: 18px; font-weight: 900; }
.muted{ color: rgba(234,240,255,0.65); font-size: 13px; }
.line{ height:1px; background: rgba(255,255,255,0.10); margin: 12px 0; }

/* ===== items ===== */
.panel-head{ display:flex; justify-content:space-between; align-items:center; margin-bottom: 10px; }

.list{ display:grid; gap: 12px; }
.item{ display:flex; gap: 14px; }
.thumb{
  width: 98px; height: 78px; border-radius: 14px; overflow:hidden;
  border: 1px solid rgba(255,255,255,0.10);
}
.thumb img{ width:100%; height:100%; object-fit:cover; }
.info{ flex:1; }
.name{ font-weight: 900; color:white; line-height: 1.2; }
.meta{ display:flex; gap:10px; align-items:center; margin-top: 8px; flex-wrap:wrap; }
.pill{
  font-size: 11px; font-weight: 900; color:#fff;
  padding: 6px 10px; border-radius: 999px;
  background: linear-gradient(90deg, rgba(236,72,153,0.24), rgba(168,85,247,0.18), rgba(56,189,248,0.18));
  border: 1px solid rgba(255,255,255,0.10);
}

.bottom{
  display:flex; align-items:center; gap: 12px;
  margin-top: 12px; flex-wrap:wrap;
}
.price{ font-size: 16px; font-weight: 950; color: white; }

/* qty */
.qty{
  display:flex; align-items:center;
  border: 1px solid rgba(255,255,255,0.10);
  border-radius: 999px;
  overflow:hidden;
}
.qty-btn{
  width: 34px; height: 32px;
  background: rgba(255,255,255,0.06);
  color: white;
  font-weight: 900;
}
.qty-btn:hover{ background: rgba(255,255,255,0.10); }
.qty-num{
  width: 34px;
  text-align:center;
  font-weight: 900;
}

.remove{
  margin-left: auto;
  color: rgba(255,255,255,0.70);
  font-weight: 800;
}
.remove:hover{ color: white; text-decoration: underline; }

/* ===== summary ===== */
.row{
  display:flex; justify-content:space-between; align-items:center;
  margin-top: 10px;
}
.value{ font-weight: 950; color: white; }
.total{ margin-top: 12px; font-size: 18px; font-weight: 950; }
.text-green{ color: #22c55e; }

.hint{
  color: rgba(234,240,255,0.60);
  font-size: 12px;
  margin-top: 12px;
}

/* empty */
.empty{
  padding: 32px 18px;
  text-align:center;
}
.empty-title{ font-weight: 950; font-size: 20px; color: white; }
.empty-desc{ margin-top: 8px; color: rgba(234,240,255,0.70); }
.mt{ margin-top: 14px; }

/* ===== buttons ===== */
.btn-primary{
  display:inline-flex; align-items:center; justify-content:center;
  padding: 12px 16px;
  border-radius: 14px;
  color: white;
  font-weight: 950;
  background: linear-gradient(90deg, #ec4899, #a855f7, #38bdf8);
  box-shadow: 0 22px 70px -50px rgba(236,72,153,0.75);
  transition: transform .18s ease, box-shadow .18s ease;
}
.btn-primary:hover{
  transform: translateY(-2px);
  box-shadow: 0 30px 95px -60px rgba(56,189,248,0.90);
}
.btn-primary:active{ transform: scale(0.98); }
.w-full{ width:100%; }

.btn-ghost{
  display:inline-flex; align-items:center; justify-content:center;
  padding: 12px 14px;
  border-radius: 14px;
  color: rgba(234,240,255,0.92);
  font-weight: 900;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.12);
  transition: transform .18s ease, background .18s ease;
}
.btn-ghost:hover{
  transform: translateY(-2px);
  background: rgba(255,255,255,0.09);
}

/* ✅ coupon */
.coupon-row{
  display:flex;
  gap:10px;
}
.coupon-in{
  width:100%;
  padding:12px 14px;
  border-radius:14px;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.12);
  color: white;
}
.coupon-in::placeholder{ color: rgba(255,255,255,0.45); }
.btn-coupon{
  padding: 12px 14px;
  border-radius: 14px;
  font-weight: 900;
  color: white;
  background: rgba(255,255,255,0.10);
  border: 1px solid rgba(255,255,255,0.14);
}
.btn-coupon:disabled{ opacity:.5; cursor:not-allowed; }
.coupon-err{
  margin-top: 10px;
  color: #fca5a5;
  font-size: 12px;
  font-weight: 800;
}
.coupon-ok{
  margin-top: 10px;
  color: rgba(234,240,255,0.70);
  font-size: 12px;
  font-weight: 800;
}
.coupon-remove{
  margin-left: 10px;
  color: white;
  text-decoration: underline;
  font-weight: 900;
}
</style>
