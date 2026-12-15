import streamlit as st

def style_background_home():
    
    st.markdown("""
        <style>
                .stApp{
                    background: #5865F2 !important
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                }
        </style>

    """, unsafe_allow_html=True)


def style_background_dashboard():
    
    st.markdown("""
        <style>
                .stApp{
                    background: #E0E3FF !important
                }
        </style>

    """, unsafe_allow_html=True)

    

def style_base_layout():
    
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&family=Outfit:wght@100..900&display=swap');
        /* Hide Top Bar of streamlit */
         
            #MainMenu, footer, header{
                visibility:hidden;
            }
        /* to remove extra space from header*/        
            .block-container {
                padding-top:1.5rem !important;
                }
            /* heading */
            h1{
               font-family: 'Climate Crisis',sans-serif !important;
                font-size: 3.5rem !important;
                line-height: 1.1 !important;
                margin-bottom:0rem !important;
                }

            h2{
               font-family: 'Climate Crisis',sans-serif !important;
                font-size: 2rem !important;
                line-height: 0.9 !important;
                margin-bottom:0rem !important;
                }

            h3, h4, p{
                font-family: 'Outfit',sans-series;
            }

            /* Streamlit st.header()/st.subheader() text */
            [data-testid="stHeader"] h1,
            [data-testid="stHeader"] h2,
            [data-testid="stHeader"] h3,
            [data-testid="stHeading"] h1,
            [data-testid="stHeading"] h2,
            [data-testid="stHeading"] h3{
                color: black !important;
            }

            /* Streamlit text inputs */
            [data-testid="stTextInput"] input,
            [data-testid="stTextArea"] textarea,
            [data-testid="stNumberInput"] input{
                color: white !important;
                -webkit-text-fill-color: white !important;
                caret-color: white !important;
                background: black !important;
            }

            [data-testid="stTextInput"] input::placeholder,
            [data-testid="stTextArea"] textarea::placeholder,
            [data-testid="stNumberInput"] input::placeholder{
                color: rgba(255, 255, 255, 0.75) !important;
                -webkit-text-fill-color: rgba(255, 255, 255, 0.75) !important;
            }
                
            /* for primary button we don't hve to write kind*/
            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s easy-in-out !important;
                }    
            
                
            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s easy-in-out !important;
                }
            
            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.24s easy-in-out !important;
                }

            button:hover{
                transform:scale(1.05)
                }
                
        </style>

    """, unsafe_allow_html=True)