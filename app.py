import streamlit as st
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image

# tittle section
st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate note summary and quizzes")
st.divider()


with st.sidebar:
    st.header("Controls")
    
    # image section
    images = st.file_uploader(
        "Upload the photos of your notes",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True
    )
    
    pil_images = []
    for image in images:
        pil_image = Image.open(image)
        pil_images.append(pil_image)
    
    if images:
        if len(images) > 3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Uploaded Images")
            col = st.columns(len(images))
            
            for i, image in enumerate(images):
                with col[i]:
                    st.image(image)
                    
    
    # difficulty section
    selected_option = st.selectbox(
        "Enter the difficulty level of the quize",
        ("Easy","Medium","Hard"),
        index=None
    )
    
    # if selected_option:
    #     st.markdown(f"You selected **{selected_option}** as difficulty of your quiz")
    # else:
    #     st.error("You must select a difficulty")
    
    
    pressed = st.button("Click the button to initiate AI",type="primary")
    

if pressed:
    if not images:
        st.error("You must upload 1 image")
    if not selected_option:
        st.error("You must select a difficulty")
    if images and selected_option:
        #note
        with st.container(border=True):
            st.subheader("Your Note")
            
            with st.spinner("AI is generating your note..."):
                generated_notes = note_generator(pil_images)
             # this portion will be replaced by the API call
                st.markdown(generated_notes)
            
        
        
        #audio trancript
        with st.container(border=True):
            st.subheader("Audio Transcript")
            with st.spinner("AI is generating your audio......"):
                
                # clearing markdown
                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("-","")
                generated_notes = generated_notes.replace("'","")
                
                
                
                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)
        
        
        #quiz
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_option}) Difficulty")
            
            with st.spinner("AI is generating your quizzes......"):
                quizzes = quiz_generator(pil_images,selected_option)
                st.markdown(quizzes)
    

    