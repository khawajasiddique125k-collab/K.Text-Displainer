import os
import whisper
import streamlit as st

st.set_page_config(page_title="K.Text Displainer", page_icon="🚀")

st.title("🚀 K.Text Displainer")
st.write("Welcome to K.Text Displainer! Yeh AI platform kisi bhi video ki voice ko minutes mein text mein badal sakta hai.")

@st.cache_resource
def load_model():
    return whisper.load_model("tiny")

model = load_model()

video_url = st.text_input("YouTube, TikTok ya kisi bhi Video ka Link dalein:", placeholder="https://...")

if st.button("Convert to Text"):
    if video_url:
        if os.path.exists("audio.mp3"):
            os.remove("audio.mp3")
            
        with st.spinner("Video se audio extract ki ja rahi hai aur AI process kar raha hai... Please wait."):
            try:
                os.system(f'yt-dlp -x --audio-format mp3 -o "audio.mp3" "{video_url}"')
                
                if not os.path.exists("audio.mp3"):
                    st.error("Error: Video download nahi ho saki. Link check karein.")
                else:
                    result = model.transcribe("audio.mp3")
                    st.success("Task Completed!")
                    st.text_area("AI Generated Text:", value=result["text"], height=300)
            except Exception as e:
                st.error(f"Koi masla agaya hai: {str(e)}")
    else:
        st.warning("Bhai, pehle video ka link to dalein!")
  
