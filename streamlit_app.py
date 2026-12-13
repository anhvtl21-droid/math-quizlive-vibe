import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(layout="wide", page_title="Math-QuizLive Vibe")
components.html(open("index.html", encoding="utf-8").read(), height=850, scrolling=True)
