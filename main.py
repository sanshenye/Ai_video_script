import streamlit as st

from qwen_utils import generate_script


st.set_page_config(page_title="Qwen 视频脚本生成器", page_icon="🎬")
st.title("🎬 Qwen 视频脚本生成器")

with st.sidebar:
    st.subheader("模型设置")
    st.caption("API Key 来源：env/qwen.env")

subject = st.text_input("💡 请输入视频主题")
video_length = st.number_input("⏱️ 视频时长（分钟）", min_value=0.1, value=1.0, step=0.1)
creativity = st.slider(
    "✨ 创造力",
    min_value=0.0,
    max_value=1.0,
    value=0.2,
    step=0.1,
    help="数值越低越稳，数值越高越发散。",
)
submit = st.button("生成脚本", type="primary")

if submit and not subject.strip():
    st.info("请输入视频主题")
    st.stop()

if submit:
    with st.spinner("Qwen 正在生成脚本，请稍等..."):
        search_result, title, script = generate_script(
            subject=subject.strip(),
            video_length=video_length,
            creativity=creativity,
        )

    st.success("视频脚本已生成")
    st.subheader("🔥 标题")
    st.write(title)
    st.subheader("📑 视频脚本")
    st.write(script)

    with st.expander("参考资料"):
        st.info(search_result)
