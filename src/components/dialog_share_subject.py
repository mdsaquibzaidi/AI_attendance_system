import streamlit as st

import segno  # to generate QR code
import io # To handle binary data



@st.dialog("Create New Subject")
def share_subject_dialog(subject_name, subject_code):
    app_domain = "http://localhost:8501"
    join_url = f"{app_domain}/?join-code={subject_code}"

    st.header("Scan to join")

    qr = segno.make(join_url)

    out = io.BytesIO()

    qr.save(out, kind='png', scale=10 , border=1)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('### copy Link')
        st.code(join_url, language="text")   # this is a way to make a copy button
        st.code(subject_code, language="text")
        st.info('Copy this link to share on Whatsapp or Email')

    with col2:
        st.markdown('### Scan to join')
        st.image(out.getvalue(), caption='QRCODE for class joining')
        