import streamlit as st
import numpy as np

from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from src.pipelines.face_pipelines import predict_attendance, train_classifier,get_face_emebedding
from PIL import Image
from src.database.db import get_all_students, create_student
import time
from src.pipelines.voice_pipelines import get_voice_embedding

def student_dashboard():
    st.header('DASHBOARD HERE')
def student_screen():

    style_background_dashboard()
    style_base_layout()

    if "student_data" in st.session_state:
        student_dashboard()
        return 
    
    cl1, cl2 = st.columns(2, vertical_alignment='center',gap='xxlarge')
    
    with cl1:
        header_dashboard()

    with cl2:
        if st.button("Go back to Home",type='secondary', key='loginbackbtn' , shortcut="control+backspace"):
            st.session_state['login_type']=None
            st.rerun()
   
    st.header('Login using passwod', text_alignment='center')
    st.space()
    st.space()

    show_registration = False

    st.header('Login using face id',text_alignment='center')
    photo_source = st.camera_input("Position your face in the center")

    if photo_source:
        img = np.array(Image.open(photo_source))

        with st.spinner('AI is scanning...'):
            detected, all_ids, num_faces = predict_attendance(img)

            if num_faces == 0:
                st.warning('Face not found!')
            elif num_faces >1 :
                st.warning('multiple faces found')
            else:
                if detected:
                    student_id = list(detected.keys())[0]
                    all_students = get_all_students()
                    student = next((s for s in all_students if s['student_id']==student_id), None)

                    if student:
                        st.session_state.is_logged_in = True
                        st.session_state.user_role = 'student'
                        st.session_state.student_data = student
                        st.toast(f'welcome back! {student['name']}')
                        time.sleep(1)
                        st.rerun()
                else:
                    st.info('Face not recongnized! you might be a new student!')
                    show_registration = True

    if show_registration:
        with st.container(border=True):
            st.header('Register new Profile')
            new_name = st.text_input("Enter your name", placeholder='E.g. Hamza Rizvi')

            st.subheader('Optional : Voice Enrollment')
            st.info("Enroll your for voice only attendance")

            audio_data = None

            try:
                audio_data = st.audio_input('Record a short phrase like I am present , MY name is wahib')
            except Exception:
                st.error('Audio Data failed')

            if st.button('Create Account', type='primary',):
                if new_name:
                    with st.spinner('Creating Profile...'):
                        img = np.array(Image.open(photo_source))
                        encodings = get_face_emebedding(img)
                        if encodings:
                            face_emb = encodings[0].tolist()

                            voice_emb = None
                            if audio_data:
                                voice_emb = get_voice_embedding(audio_data.read())

                            response_data = create_student(new_name, face_embedding=face_emb, voice_embedding=voice_emb)

                            if response_data:
                                train_classifier()
                                st.session_state.is_logged_in = True
                                st.session_state.user_role = 'student'
                                st.session_state.student_data = response_data[0]
                                st.toast(f'profile created successfully {new_name}')
                                time.sleep(1)
                                st.rerun()   
                        else:
                            st.error('couldnt capture your facial features for registration')       
                else:
                    st.warning('Please enter your name!')

    footer_dashboard()