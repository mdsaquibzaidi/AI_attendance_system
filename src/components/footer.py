import streamlit as st

def footer_home():

    logo_url = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT1T24tgvHC7ekg-lBXiUB8IwynYXYkZYEoyg&s"
    st.markdown(f"""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; item-align:center"> 
            <p style="font-weight:bold; color:white;"> created with zaidi</p>
            <img src='{logo_url}' style='max-height:25px' />
        </div>

                """, unsafe_allow_html=True)
    
def footer_dashboard():

    logo_url = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT1T24tgvHC7ekg-lBXiUB8IwynYXYkZYEoyg&s"
    st.markdown(f"""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; item-align:center"> 
            <p style="font-weight:bold; color:black;"> created with zaidi</p>
            <img src='{logo_url}' style='max-height:25px' />
        </div>

                """, unsafe_allow_html=True)