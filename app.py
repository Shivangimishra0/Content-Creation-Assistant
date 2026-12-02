import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from docx import Document


# =========================================================
# 1. LOAD API KEY
# =========================================================

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    st.error("GEMINI_API_KEY is not set. Please add it to your .env file.")
    st.stop()

client = genai.Client(api_key=GEMINI_API_KEY)


# =========================================================
# 2. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Content Creation Assistant",
    page_icon="✍️",
    layout="wide"
)

st.title("✍️ Content Creation Assistant")

st.write(
    "Create high-quality content using Generative AI."
)


# =========================================================
# 3. SIDEBAR SETTINGS
# =========================================================

st.sidebar.title("⚙️ Content Settings")

content_type = st.sidebar.selectbox(
    "Content Type",
    [
        "Blog",
        "Article",
        "Social Media Post",
        "Product Description",
        "Email",
        "Advertisement"
    ]
)

tone = st.sidebar.selectbox(
    "Tone",
    [
        "Professional",
        "Friendly",
        "Creative",
        "Formal",
        "Simple",
        "Persuasive"
    ]
)

length = st.sidebar.selectbox(
    "Length",
    [
        "Short",
        "Medium",
        "Long"
    ]
)


# =========================================================
# 4. USER INPUT
# =========================================================

topic = st.text_input(
    "Enter your topic...",
    placeholder="Example: Artificial Intelligence in Education"
)

audience = st.text_input(
    "Target Audience",
    placeholder="Example: College Students"
)


# =========================================================
# 5. AI CONTENT GENERATION FUNCTION
# =========================================================

def generate_content(
    topic,
    content_type,
    tone,
    length,
    audience
):

    prompt = f"""
You are an expert content writer.

Create a {content_type} about:

Topic:
{topic}

Writing Tone:
{tone}

Content Length:
{length}

Target Audience:
{audience}

Requirements:
- Write original content.
- Use correct grammar.
- Make the content engaging.
- Make it easy to understand.
- Use headings when appropriate.
- Avoid unnecessary repetition.
- Make the content suitable for the target audience.
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text


# =========================================================
# 6. GENERATE CONTENT BUTTON
# =========================================================

if st.button("Generate Content"):

    if not topic.strip():
        st.warning("Please enter a topic.")

    else:

        if not audience.strip():
            audience = "General audience"

        with st.spinner("Generating content..."):

            try:

                result = generate_content(
                    topic=topic,
                    content_type=content_type,
                    tone=tone,
                    length=length,
                    audience=audience
                )

                # Store generated content
                st.session_state.generated_content = result

            except Exception as e:

                st.error(
                    f"Something went wrong: {e}"
                )


# =========================================================
# 7. DISPLAY GENERATED CONTENT
# =========================================================

if "generated_content" in st.session_state:

    st.subheader("Generated Content")

    edited_content = st.text_area(
        "Edit your content:",
        value=st.session_state.generated_content,
        height=500
    )

    # Update session state with edited content
    st.session_state.generated_content = edited_content


    # =====================================================
    # 8. WORD COUNT
    # =====================================================

    word_count = len(edited_content.split())

    st.write(f"**Word Count:** {word_count}")


    # =====================================================
    # 9. CREATE WORD DOCUMENT
    # =====================================================

    def create_word_document(content):

        document = Document()

        document.add_heading(
            "Generated Content",
            level=1
        )

        document.add_paragraph(content)

        file_path = "generated_content.docx"

        document.save(file_path)

        return file_path


    # Create document
    file_path = create_word_document(
        edited_content
    )


    # =====================================================
    # 10. DOWNLOAD WORD DOCUMENT
    # =====================================================

    with open(file_path, "rb") as file:

        st.download_button(
            label="📥 Download Word Document",
            data=file,
            file_name="generated_content.docx",
            mime=(
                "application/vnd.openxmlformats-officedocument."
                "wordprocessingml.document"
            )
        )


# =========================================================
# 11. CLEAR BUTTON
# =========================================================

if st.sidebar.button("🗑️ Clear Generated Content"):

    if "generated_content" in st.session_state:

        del st.session_state.generated_content

    st.rerun()