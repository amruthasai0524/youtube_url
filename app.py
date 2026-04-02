import streamlit as st
import markdown
from utils import *

st.set_page_config(page_title="YouTube AI Summarizer", page_icon="🎥")

st.title("🎥 AI YouTube Summarizer (Advanced)")

url = st.text_input("Enter YouTube URL")

if st.button("Generate"):
    if not url:
        st.warning("Please enter a URL")
    else:
        video_id = extract_video_id(url)

        if not video_id:
            st.error("Invalid URL")
        else:
            with st.spinner("Fetching transcript..."):
                transcript = get_transcript(video_id)

            if transcript is None:
                st.error("❌ No transcript found. Try another video.")
                st.info(whisper_fallback())
            else:
                with st.spinner("Generating AI content..."):
                    summary = generate_summary(transcript)
                    article = generate_article(transcript)
                    keywords = generate_keywords(transcript)
                    title = generate_title(transcript)

                st.subheader("🔥 Generated Title")
                st.write(title)

                st.subheader("📌 Summary")
                st.write(summary)

                st.subheader("🔍 SEO Keywords")
                st.write(keywords)

                st.subheader("📰 Article")
                st.markdown(article)

                html = markdown.markdown(article)

                st.subheader("🌐 HTML Code")
                st.code(html, language="html")

                st.download_button(
                    label="Download Article",
                    data=article,
                    file_name="article.md"
                )