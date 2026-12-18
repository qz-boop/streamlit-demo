import streamlit as st

st.title("Streamlit 作业演示")
st.write("部署成功！")

user_name = st.text_input("请输入你的名字：")
if user_name:
    st.success(f"欢迎你，{user_name}")

num = st.slider("滑动选择数字", min_value=0, max_value=100)
st.write(f"你选择的数字是：{num}")
