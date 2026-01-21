<template>
  <div class="page">
    <!-- subtle background accents (white base) -->
    <div class="bg-accents" aria-hidden="true">
      <div class="blob b1"></div>
      <div class="blob b2"></div>
      <div class="blob b3"></div>
      <div class="noise"></div>
    </div>

    <main class="container">
      <!-- HERO -->
      <section class="fx-card card-hero">
        <div class="content-grid">
          <!-- left -->
          <div>
            <p class="badge">✨ About LernC</p>

            <h1 class="title">
              เรียนสนุก เข้าใจง่าย
              <span class="title-sub">พร้อมพัฒนาทักษะจริง</span>
            </h1>

            <p class="desc">
              LernC คือแพลตฟอร์มคอร์สออนไลน์ที่ตั้งใจทำให้การเรียน “เข้าถึงง่าย” และ “นำไปใช้ได้จริง”
              ด้วยเนื้อหาที่กระชับ ชัดเจน และมีเส้นทางการเรียนที่เหมาะกับทุกระดับ
            </p>

            <div class="btn-row">
              <NuxtLink to="/courses" class="btn-primary">ดูคอร์สทั้งหมด →</NuxtLink>
              <NuxtLink to="/" class="btn-ghost">กลับหน้าแรก</NuxtLink>
            </div>
          </div>

          <!-- right stats -->
          <div class="stats">
            <div class="fx-card card-stat">
              <p class="stat-label">คอร์สทั้งหมด</p>
              <p class="stat-value">50+</p>
            </div>
            <div class="fx-card card-stat">
              <p class="stat-label">ผู้เรียน</p>
              <p class="stat-value">1,000+</p>
            </div>
            <div class="fx-card card-stat">
              <p class="stat-label">เส้นทางการเรียน</p>
              <p class="stat-value">10+</p>
            </div>
            <div class="fx-card card-stat">
              <p class="stat-label">รีวิวเฉลี่ย</p>
              <p class="stat-value">4.8★</p>
            </div>
          </div>
        </div>
      </section>

      <!-- MISSION / VISION -->
      <section class="two-col">
        <div class="fx-card card-panel">
          <h2 class="h2">พันธกิจ (Mission)</h2>
          <div class="divider"></div>
          <p class="p">
            สร้างประสบการณ์การเรียนออนไลน์ที่สนุกและเข้มข้น ให้ผู้เรียนได้ทักษะที่นำไปใช้จริง
            พร้อมเครื่องมือและตัวอย่างที่ชัดเจน
          </p>
          <ul class="list">
            <li>• เนื้อหาเป็นระบบ เรียนตามเส้นทางได้</li>
            <li>• อัปเดตสม่ำเสมอตามเทรนด์</li>
            <li>• ใช้งานง่ายทั้งมือถือและคอม</li>
          </ul>
        </div>

        <div class="fx-card card-panel">
          <h2 class="h2">วิสัยทัศน์ (Vision)</h2>
          <div class="divider"></div>
          <p class="p">
            เป็นแพลตฟอร์มเรียนออนไลน์ที่ช่วยให้คนไทยพัฒนาทักษะและต่อยอดอาชีพได้จริง
            โดยเน้นคุณภาพ และความคุ้มค่า
          </p>

          <div class="pill-row">
            <span class="pill">Learn • Practice • Grow</span>
            <span class="pill">Simple & Practical</span>
            <span class="pill">Career-ready</span>
          </div>
        </div>
      </section>

      <!-- VALUES -->
      <section class="fx-card card-panel">
        <h2 class="h2 big">สิ่งที่เราให้ความสำคัญ</h2>
        <p class="p muted">
          รายละเอียดเล็ก ๆ ที่ทำให้ประสบการณ์การเรียนดู “โปร” และใช้งานได้จริง
        </p>

        <div class="values">
          <div class="fx-card card-mini">
            <p class="mini-title">คุณภาพเนื้อหา</p>
            <p class="mini-desc">กระชับ เข้าใจง่าย พร้อมตัวอย่างจริง</p>
          </div>
          <div class="fx-card card-mini">
            <p class="mini-title">เส้นทางการเรียน</p>
            <p class="mini-desc">มีลำดับ เรียนต่อได้ไม่หลงทาง</p>
          </div>
          <div class="fx-card card-mini">
            <p class="mini-title">ประสบการณ์ผู้ใช้</p>
            <p class="mini-desc">UI สวย ใช้งานง่าย ลื่นไหล</p>
          </div>
          <div class="fx-card card-mini">
            <p class="mini-title">คุ้มค่า</p>
            <p class="mini-desc">ราคาสมเหตุสมผล ได้ทักษะจริง</p>
          </div>
        </div>
      </section>

      <!-- CTA -->
      <section class="fx-card card-cta">
        <div class="cta-inner">
          <div>
            <h3 class="cta-title">พร้อมเริ่มเรียนแล้วใช่ไหม?</h3>
            <p class="cta-desc">เลือกคอร์สที่เหมาะกับคุณ แล้วเริ่มอัปสกิลได้ทันที</p>
          </div>
          <NuxtLink to="/courses" class="btn-primary">ไปที่คอร์ส →</NuxtLink>
        </div>
      </section>
    </main>
  </div>
</template>

<script setup>
import { onMounted, onBeforeUnmount } from 'vue'

let cleanupFns = []

onMounted(() => {
  const cards = Array.from(document.querySelectorAll('.fx-card'))

  const bind = (el) => {
    const onMove = (e) => {
      const r = el.getBoundingClientRect()
      const x = ((e.clientX - r.left) / r.width) * 100
      const y = ((e.clientY - r.top) / r.height) * 100
      el.style.setProperty('--mx', `${x}%`)
      el.style.setProperty('--my', `${y}%`)
      el.style.setProperty('--glow', '1')
    }
    const onLeave = () => el.style.setProperty('--glow', '0')

    el.addEventListener('pointermove', onMove, { passive: true })
    el.addEventListener('pointerleave', onLeave, { passive: true })
    return () => {
      el.removeEventListener('pointermove', onMove)
      el.removeEventListener('pointerleave', onLeave)
    }
  }

  cleanupFns = cards.map(bind)
})

onBeforeUnmount(() => {
  cleanupFns.forEach((fn) => fn?.())
  cleanupFns = []
})
</script>

<style scoped>
/* ===== page + spacing (จัดระยะใหม่ให้พอดี) ===== */
/* ===== page + spacing (DARK) ===== */
.page{
  position: relative;
  min-height: 100vh;
  overflow: hidden;
  background: #070A12;            /* ดำสนิทแบบพรีเมียม */
  color: #EAF0FF;
}
.container{
  position: relative;
  max-width: 1100px;
  margin: 0 auto;
  padding: 110px 24px 84px;
  display: flex;
  flex-direction: column;
  gap: 18px;
}

/* ===== background accents (dark) ===== */
.bg-accents{ position:absolute; inset:0; pointer-events:none; }
.blob{
  position:absolute;
  border-radius: 999px;
  filter: blur(90px);
  opacity: .60;
  transform: translateZ(0);
}
.b1{
  width:560px; height:560px; left:-240px; top:20px;
  background: radial-gradient(circle at 30% 30%, rgba(236,72,153,.55), transparent 62%);
}
.b2{
  width:560px; height:560px; right:-260px; top:140px;
  background: radial-gradient(circle at 30% 30%, rgba(56,189,248,.45), transparent 62%);
}
.b3{
  width:720px; height:720px; left:16%; bottom:-440px;
  background: radial-gradient(circle at 30% 30%, rgba(168,85,247,.42), transparent 62%);
}
.noise{
  position:absolute; inset:0;
  opacity: .10;
  mix-blend-mode: overlay;
  background-image:url('data:image/svg+xml;utf8,<svg xmlns=%22http://www.w3.org/2000/svg%22 width=%22120%22 height=%22120%22><filter id=%22n%22><feTurbulence type=%22fractalNoise%22 baseFrequency=%220.9%22 numOctaves=%222%22 stitchTiles=%22stitch%22/></filter><rect width=%22120%22 height=%22120%22 filter=%22url(%23n)%22 opacity=%220.35%22/></svg>');
}

/* ===== premium card base + mouse glow + shine (DARK) ===== */
.fx-card{
  position: relative;
  overflow: hidden;
  border-radius: 22px;

  background: linear-gradient(135deg, #0B1020 0%, #0A0E1A 60%, #070A12 100%);
  border: 1px solid rgba(255,255,255,0.10);

  box-shadow:
    0 18px 60px -45px rgba(0,0,0,0.85),
    0 1px 0 rgba(255,255,255,0.06) inset;

  transform: translateZ(0);
}

/* glow follows mouse */
.fx-card::after{
  content:"";
  position:absolute;
  inset:0;
  pointer-events:none;
  background:
    radial-gradient(560px circle at var(--mx, 50%) var(--my, 50%),
      rgba(236,72,153,0.24),
      rgba(56,189,248,0.16) 42%,
      rgba(168,85,247,0.12) 58%,
      transparent 72%
    );
  opacity: calc(var(--glow, 0) * 1);
  transition: opacity .16s ease;
}

/* shine on hover */
.fx-card::before{
  content:"";
  position:absolute;
  top:-40%;
  left:-60%;
  width:65%;
  height:180%;
  pointer-events:none;
  transform: skewX(-18deg) translateX(-40%);
  background: linear-gradient(90deg,
    transparent,
    rgba(255,255,255,0.20),
    rgba(255,255,255,0.08),
    transparent
  );
  opacity: 0;
}
.fx-card:hover::before{
  opacity: .95;
  animation: shine 1.1s ease forwards;
}
@keyframes shine{
  0%   { transform: skewX(-18deg) translateX(-60%); }
  100% { transform: skewX(-18deg) translateX(260%); }
}

/* ===== card themes ===== */
.card-hero{
  padding: 28px;
  background:
    radial-gradient(circle at 18% 20%, rgba(236,72,153,0.20), transparent 55%),
    radial-gradient(circle at 82% 30%, rgba(56,189,248,0.16), transparent 60%),
    radial-gradient(circle at 50% 120%, rgba(168,85,247,0.14), transparent 60%),
    linear-gradient(135deg, #0B1020 0%, #090D18 60%, #070A12 100%);
  border: 1px solid rgba(255,255,255,0.12);
}
@media (min-width: 768px){
  .card-hero{ padding: 34px; }
}
.card-panel{ padding: 26px; }
.card-stat{
  padding: 16px;
  background: linear-gradient(135deg, rgba(255,255,255,0.06), rgba(255,255,255,0.02));
}
.card-mini{
  padding: 16px;
  background: linear-gradient(135deg, rgba(255,255,255,0.06), rgba(255,255,255,0.02));
}
.card-cta{
  padding: 24px;
  background: linear-gradient(135deg, #05070E 0%, #090B12 60%, #070A12 100%);
  border: 1px solid rgba(255,255,255,0.10);
}

/* ===== layout grids ===== */
.content-grid{
  position: relative;
  z-index: 1;
  display: grid;
  grid-template-columns: 1fr;
  gap: 18px;
}
@media (min-width: 768px){
  .content-grid{
    grid-template-columns: 1.2fr 1fr;
    gap: 22px;
    align-items: stretch;
  }
}
.stats{
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
}
.two-col{
  display: grid;
  grid-template-columns: 1fr;
  gap: 14px;
}
@media (min-width: 768px){
  .two-col{ grid-template-columns: 1fr 1fr; gap: 16px; }
}

/* ===== typography (dark) ===== */
.badge{
  display:inline-flex;
  align-items:center;
  gap:8px;
  font-size:12px;
  font-weight:900;
  color:#fff;
  padding:8px 12px;
  border-radius:999px;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.10);
}
.title{
  margin-top: 14px;
  font-size: 38px;
  line-height: 1.05;
  font-weight: 950;
  letter-spacing: -0.02em;
  color: #ffffff;
}
.title-sub{
  display:block;
  color: rgba(234,240,255,0.78);
  font-weight: 900;
  margin-top: 6px;
}
.desc{
  margin-top: 12px;
  color: rgba(234,240,255,0.72);
  line-height: 1.7;
  max-width: 580px;
}
.h2{
  font-size: 18px;
  font-weight: 900;
  color: #ffffff;
}
.h2.big{ font-size: 20px; }
.divider{
  margin-top: 12px;
  height: 1px;
  background: rgba(255,255,255,0.10);
}
.p{
  margin-top: 12px;
  color: rgba(234,240,255,0.72);
  line-height: 1.7;
}
.p.muted{ color: rgba(234,240,255,0.62); }
.list{
  margin-top: 14px;
  color: rgba(234,240,255,0.70);
  display: grid;
  gap: 8px;
}

/* ===== stats ===== */
.stat-label{
  color: rgba(234,240,255,0.65);
  font-size: 12px;
  font-weight: 700;
}
.stat-value{
  color: #ffffff;
  font-size: 30px;
  font-weight: 950;
  margin-top: 6px;
  letter-spacing: -0.02em;
}

/* ===== pills ===== */
.pill-row{ margin-top: 14px; display:flex; flex-wrap:wrap; gap:10px; }
.pill{
  font-size: 12px;
  font-weight: 900;
  padding: 8px 12px;
  border-radius: 999px;
  color: #ffffff;
  background: linear-gradient(90deg,
    rgba(236,72,153,0.22),
    rgba(168,85,247,0.18),
    rgba(56,189,248,0.18)
  );
  border: 1px solid rgba(255,255,255,0.12);
}

/* ===== value cards ===== */
.values{
  margin-top: 16px;
  display:grid;
  grid-template-columns: 1fr;
  gap: 12px;
}
@media (min-width: 640px){
  .values{ grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (min-width: 1024px){
  .values{ grid-template-columns: repeat(4, minmax(0, 1fr)); }
}
.mini-title{ font-weight: 900; color:#ffffff; }
.mini-desc{
  margin-top: 6px;
  font-size: 13px;
  color: rgba(234,240,255,0.66);
  line-height: 1.6;
}

/* ===== buttons ===== */
.btn-row{ margin-top: 16px; display:flex; flex-wrap:wrap; gap:10px; }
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

.btn-ghost{
  display:inline-flex; align-items:center; justify-content:center;
  padding: 12px 16px;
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

/* ===== CTA ===== */
.cta-inner{
  position: relative;
  z-index: 1;
  display:flex;
  flex-direction: column;
  gap: 14px;
}
@media (min-width: 768px){
  .cta-inner{ flex-direction: row; align-items: center; justify-content: space-between; gap: 18px; }
}
.cta-title{
  color: #fff;
  font-weight: 950;
  font-size: 22px;
  letter-spacing: -0.01em;
}
.cta-desc{
  color: rgba(234,240,255,0.75);
  margin-top: 6px;
}

/* ===== responsive title tweak ===== */
@media (max-width: 420px){
  .title{ font-size: 32px; }
}

</style>
