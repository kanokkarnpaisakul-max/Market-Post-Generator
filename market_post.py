import streamlit as st

st.set_page_config(page_title="Market Post Generator", page_icon="📈", layout="centered")

st.markdown("<h1 style='text-align: center; color: #1E90FF;'>📊 Market Post Generator</h1>", unsafe_allow_html=True)
st.markdown("---")

# --- Input Section ---
st.header("กรอกข้อมูลตลาด")
hook = st.text_input("📰 ข่าว/Hook", "Fitch ปรับลดเครดิตไทย เหตุการเมืองไม่เสถียร นักลงทุนจับตาเลือกตั้งปีหน้า")
spot = st.number_input("💹 Spot SET50", value=828)
u25 = st.number_input("📈 SET50 Futures U25", value=823)
z25 = st.number_input("📉 SET50 Futures Z25", value=817)
basis = spot - u25
sectors = st.text_input("🏢 หุ้น/sector ที่น่าจับตา (คั่นด้วย comma)", "Banking, Energy, Defensive")

st.markdown("---")

# --- Button to Generate Post ---
if st.button("✨ Generate Post"):
    post = f"""
### 🔥 {hook}

**ตัวเลขสำคัญ:**  
- Spot: {spot}  
- U25: {u25}  
- Z25: {z25}  
- Basis Spot–U25: {basis} จุด ({'discount' if basis>0 else 'premium'})

**ตีความ:**  
- 🕒 ระยะสั้น: ตลาดแกว่งเล็กน้อย → ระวัง short-term  
- 📊 ระยะกลาง: Discount/premium อาจสื่อถึงการหมุนพอร์ตของสถาบัน  
- 🌐 ระยะยาว: ปัจจัยใหญ่ เช่น การเมือง, เครดิต, sentiment นักลงทุนต่างชาติ  
- 🔎 หุ้น/สินทรัพย์ที่น่าจับตา: {sectors}

**Mindset นักลงทุน:**  
💡 มอง risk–reward มากกว่า spot ราคาตรงหน้า  
Discount/premium ของ futures อาจเป็นสัญญาณสำหรับ long-term positioning

**สรุป:**  
SET50 แนวรับ–แนวต้าน: {spot}  
ถ้าหลุด → {spot-10}-{spot-15}  
❓ เธอคิดว่า Z25 discount {spot - z25} จุด สะท้อนเกินจริงหรือแค่สัญญาณสถาบันหมุนพอร์ต?
"""
    st.success("Generated Post ✅")
    st.text_area("📋 Copy & Paste สำหรับโพสต์เพจ", post, height=450)
