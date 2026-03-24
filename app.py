import streamlit as st
import time

st.set_page_config(page_title="System Alert", layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: black; }
    .status-text { color: #00FF00; font-size: 30px; text-align: center; font-family: 'Courier New', monospace; margin-bottom: 20px; }
    .danger-text { color: #FF0000; font-size: 40px; text-align: center; font-family: 'Courier New', monospace; font-weight: bold; }
    .stProgress > div > div > div > div { background-color: #00FF00; }
    </style>
    """, unsafe_allow_html=True)

st.write("")
placeholder = st.empty()
progress_bar = st.progress(0)

for i in range(100):
    time.sleep(0.05)
    progress_bar.progress(i + 1)
    placeholder.markdown(f'<div class="status-text">핸드폰 초기화중.... {i+1}%</div>', unsafe_allow_html=True)

time.sleep(0.5)
progress_bar.empty()
placeholder.markdown('<div class="danger-text">⚠️ 핸드폰 초기화 완료! ⚠️<br><br>이제 이 창을 닫으셔도 됩니다!</div>', unsafe_allow_html=True)

time.sleep(1.0)
progress_bar.empty()


placeholder.markdown('<div class="danger-text">⚠️ 핸드폰 초기화 완료! ⚠️<br><br>이제 이 창을 닫으셔도 됩니다!</div>', unsafe_allow_html=True)


time.sleep(3.0) 
st.divider()
st.subheader("😎 제작: Twinkle")
st.write("---")
st.info("※ 이것은 장난으로 제작되었으며 실제로 핸드폰에는 영향이 없습니다. ※")
st.balloons() 

