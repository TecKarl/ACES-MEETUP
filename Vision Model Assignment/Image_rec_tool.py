import requests
import streamlit as st
from groq import Groq
import dotenv
import base64
import os

dotenv.load_dotenv()
key = os.getenv("GROQ_API_KEY")


st.title("TecKarl's Vision Tool")
st.subheader("Select how you want to upload your image")
tab1, tab2 = st.tabs(["Image Uploader🤖", "URL Uploader👾"])
client = Groq(api_key = key)

with tab1:
    image_path = st.file_uploader("Insert your picture here", type = ["jpg", "jpeg", "png", "gif"])
    if image_path is not None:
        base64_image = base64.b64encode(image_path.read()).decode("utf-8")
        st.image(image_path, caption = "Uploaded Image")


        def get_file_desc(base64_image):
            chat_completion = client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": "What's in this image?"},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}",
                                },
                            },
                        ],
                    }
                ],
                model="meta-llama/llama-4-scout-17b-16e-instruct",
            )
            return chat_completion.choices[0].message.content
        

    output_area = st.empty()
    if st.button("Analyze Image"):
        with st.spinner("Analyzing..."):
            output_area.subheader("Image description")
            output_area.write(get_file_desc(base64_image)) # type: ignore
    
    

        if st.button("Clear"):
            output_area.empty()


with tab2:
    st.subheader("URL Upload Version")
    
    #Function that downloads the image from the URL and encodes it in base64 format
    def encode_url_image(image_url):
        response = requests.get(image_url)
        return base64.b64encode(response.content).decode("utf-8")
        
    image_url = st.text_input("Insert URL here")
    if image_url.strip():
        base64_picture = encode_url_image(image_url)
        st.image(image_url, caption = "Uploaded Image URL")
    
        def get_url_desc(base64_picture):
            chat_completion = client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": "What's in this image?"},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_picture}",
                                },
                            },
                        ],
                    }
                ],
                model="meta-llama/llama-4-scout-17b-16e-instruct",
            )
            return chat_completion.choices[0].message.content
        
    analysis_box = st.empty()
    if st.button("Scan Image"):
        with st.spinner("Scanning..."):
            analysis_box.subheader("Scan Results")
            analysis_box.write(get_url_desc(base64_picture)) # type: ignore


    
        if st.button("Clear Scan Results"):
            analysis_box.empty()

    
    