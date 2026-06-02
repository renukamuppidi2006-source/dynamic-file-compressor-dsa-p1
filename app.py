from pypdf import PdfReader
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.huffman import HuffmanCoding
from src.decompressor import decompress_file

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Dynamic File Compression Utility",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Dynamic File Compression Utility")
st.subheader("DSA Project using Huffman Coding")

# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload TXT or PDF File",
    type=["txt", "pdf"]
)

if uploaded_file:

    try:

        # PDF FILE
        if uploaded_file.name.endswith(".pdf"):

            reader = PdfReader(uploaded_file)

            text = ""

            for page in reader.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text

        # TXT FILE
        else:

            text = uploaded_file.read().decode("utf-8")

    except Exception as e:

        st.error(f"Error reading file: {e}")
        st.stop()

    if not text.strip():

        st.warning("No readable text found.")
        st.stop()

    # --------------------------------------------------
    # HUFFMAN PROCESSING
    # --------------------------------------------------

    huffman = HuffmanCoding()

    frequency = huffman.build_frequency_table(text)

    heap = huffman.build_heap(frequency)

    root = huffman.build_tree(heap)

    huffman.generate_codes(root)

    encoded_text = huffman.encode(text)

    decoded_text = decompress_file(
        encoded_text,
        huffman
    )

    # --------------------------------------------------
    # ORIGINAL TEXT
    # --------------------------------------------------

    st.header("📄 Original Text")

    st.text_area(
        "Input Content",
        text,
        height=200
    )

    # --------------------------------------------------
    # STATISTICS
    # --------------------------------------------------

    original_size = len(text.encode())

    compressed_size = max(
        1,
        len(encoded_text) // 8
    )

    compression_ratio = compressed_size / original_size

    saved_space = original_size - compressed_size

    st.header("📊 Compression Statistics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Original Size",
        f"{original_size} Bytes"
    )

    col2.metric(
        "Compressed Size",
        f"{compressed_size} Bytes"
    )

    col3.metric(
        "Compression Ratio",
        f"{compression_ratio:.2f}"
    )

    col4.metric(
        "Space Saved",
        f"{saved_space} Bytes"
    )

    # --------------------------------------------------
    # FREQUENCY TABLE
    # --------------------------------------------------

    st.header("📋 Character Frequency Table")

    freq_df = pd.DataFrame(
        frequency.items(),
        columns=[
            "Character",
            "Frequency"
        ]
    )

    st.dataframe(
        freq_df,
        use_container_width=True
    )

    # --------------------------------------------------
    # BAR CHART
    # --------------------------------------------------

    st.header("📈 Frequency Distribution")

    fig, ax = plt.subplots(
        figsize=(10, 4)
    )

    ax.bar(
        freq_df["Character"].astype(str),
        freq_df["Frequency"]
    )

    ax.set_xlabel("Character")
    ax.set_ylabel("Frequency")

    st.pyplot(fig)

    # --------------------------------------------------
    # TOP 10 CHARACTERS
    # --------------------------------------------------

    st.header("🔥 Top Frequent Characters")

    top_chars = sorted(
        frequency.items(),
        key=lambda x: x[1],
        reverse=True
    )[:10]

    top_df = pd.DataFrame(
        top_chars,
        columns=[
            "Character",
            "Frequency"
        ]
    )

    st.table(top_df)

    # --------------------------------------------------
    # HUFFMAN CODES
    # --------------------------------------------------

    st.header("🌳 Huffman Codes")

    code_df = pd.DataFrame(
        huffman.codes.items(),
        columns=[
            "Character",
            "Code"
        ]
    )

    st.dataframe(
        code_df,
        use_container_width=True
    )

    # --------------------------------------------------
    # TREE STATS
    # --------------------------------------------------

    st.header("🌲 Huffman Statistics")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Unique Characters",
        len(frequency)
    )

    c2.metric(
        "Total Characters",
        len(text)
    )

    c3.metric(
        "Encoded Bits",
        len(encoded_text)
    )

    # --------------------------------------------------
    # ENCODED DATA
    # --------------------------------------------------

    st.header("🔐 Encoded Data")

    st.text_area(
        "Binary Output",
        encoded_text,
        height=200
    )

    st.download_button(
        label="📥 Download Encoded Data",
        data=encoded_text,
        file_name="compressed_output.txt",
        mime="text/plain"
    )

    # --------------------------------------------------
    # DECODED DATA
    # --------------------------------------------------

    st.header("🔓 Decoded Text")

    st.text_area(
        "Recovered Text",
        decoded_text,
        height=200
    )

    st.download_button(
        label="📥 Download Decoded File",
        data=decoded_text,
        file_name="decoded_output.txt",
        mime="text/plain"
    )

    # --------------------------------------------------
    # VERIFICATION
    # --------------------------------------------------

    st.header("✅ Verification")

    if text == decoded_text:

        st.success(
            "Lossless Compression Successful"
        )

    else:

        st.error(
            "Verification Failed"
        )

    # --------------------------------------------------
    # SMALL PIE CHART
    # --------------------------------------------------

    st.header("🥧 Compression Visualization")

    left, center, right = st.columns([1, 2, 1])

    with center:

        fig2, ax2 = plt.subplots(
            figsize=(4, 4)
        )

        ax2.pie(
            [compressed_size, saved_space],
            labels=[
                "Compressed",
                "Saved"
            ],
            autopct="%1.1f%%"
        )

        ax2.set_title(
            "Compression Savings"
        )

        st.pyplot(fig2)

else:

    st.info(
        "Upload a TXT or PDF file to begin."
    )