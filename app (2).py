import streamlit as st

#settingwebsite
st.set_page_config(
    page_title="BOOKING MUSIC FESTIVAL",
    page_icon="🎟️"
)

#setticketprice
prices = {
    "Standard":100,
    "VIP":250,
    "premium":400
}

#แสดงหัวข้อเว็บ
st.title("🎟️BOOKING MUSIC FESTIVAL")
st.write("ระบบจำหน่ายตั๋วออนไลน์")

st.divider()

#แสดงประเภทตั๋ว
st.subheader("ประเภทตั๋ว")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Standard")
  st.write("100 บาท")

with col2:
  st.info("VIP")
  st.write("250 บาท")

with col3:
  st.info("Premium")
  st.write("400 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกประเภทตั๋ว",
    ["Standard","VIP","Preamium"]
)
quantity = st.number_input(
    "จำนวนตั๋ว",
    min_value=1,
    max_value=10,
    value=1
)

#คำนวนราคาตั๋ว
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อตั๋ว: ",price,"บาท")
st.write("จำนวน: ",quantity,"ใบ")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันคำสั่งซื้อ"):
  if name ==" ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้อตั๋วเรียนร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("ประเภทตั๋ว:",ticket)
    st.write("จำนวน:",quantity,"ใบ")
    st.write("ราคาต่อตั๋ว",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("BOOKING MUSIC FESTIVAL")
