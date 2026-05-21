import streamlit as st
from swap import swap_faces
from PIL import Image
import numpy as np
import io

# PAGE CONFIG
st.set_page_config(
    page_title="Face Swap Studio",
    layout="wide"
)

# LIGHT UI STYLE
st.markdown("""
<style>
body {
    background-color: #f6f7fb;
}
.block-container {
    padding-top: 2rem;
}
.stButton button {
    background-color: #3b82f6;
    color: white;
    font-size: 18px;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.title("Face Swap Studio")
st.caption("Upload a clear source face and target image to generate a face swap.")

# SESSION STATE FOR HISTORY
if "history" not in st.session_state:
    st.session_state.history = []

# SIDEBAR SETTINGS
st.sidebar.header("⚙ Settings")

enhance = st.sidebar.checkbox("Face Enhancement", True)
resolution = st.sidebar.slider("Output Resolution", 256, 1024, 512)

st.sidebar.markdown("---")
st.sidebar.write("Face Swap Studio")

# UPLOAD AREA
col1, col2 = st.columns(2)

with col1:
    source_file = st.file_uploader(
        "Upload Source Face",
        type=["png","jpg","jpeg"]
    )

with col2:
    target_file = st.file_uploader(
        "Upload Target Image",
        type=["png","jpg","jpeg"]
    )

# SHOW PREVIEW
if source_file and target_file:

    source_img = Image.open(source_file)
    target_img = Image.open(target_file)

    st.subheader("Preview")

    p1, p2 = st.columns(2)

    with p1:
        st.image(source_img, caption="Source Face", width="stretch")

    with p2:
        st.image(target_img, caption="Target Image", width="stretch")

    st.markdown("---")

    # GENERATE BUTTON
    if st.button("🚀 Generate Face Swap"):

        progress = st.progress(0)

        for i in range(100):
            progress.progress(i + 1)

        with st.spinner("Generating face swap..."):

            result = swap_faces(source_img, target_img)

        result_img = Image.fromarray(result)

        # SAVE HISTORY
        st.session_state.history.append(result_img)

        st.success("Face swap generated!")

        # BEFORE / AFTER
        st.subheader("Result Comparison")

        r1, r2 = st.columns(2)

        with r1:
            st.image(target_img, caption="Original")

        with r2:
            st.image(result_img, caption="Face Swapped")

        # DOWNLOAD
        buf = io.BytesIO()
        result_img.save(buf, format="PNG")

        st.download_button(
            label="⬇ Download Result",
            data=buf.getvalue(),
            file_name="faceswap.png",
            mime="image/png"
        )

# RESULT HISTORY
if st.session_state.history:

    st.markdown("---")
    st.subheader("🖼 Generated Images")

    cols = st.columns(4)

    for i, img in enumerate(st.session_state.history):
        cols[i % 4].image(img, width="stretch")