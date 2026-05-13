import streamlit as st
import pandas as pd
import datetime
from PIL import Image
import plotly.express as px
import plotly.graph_objects as go

df = pd.read_excel('AdidasSalesdata.xlsx')
st.set_page_config(layout = 'wide')
st.markdown('<style>div.block-container{padding-top:2rem;}</style>',unsafe_allow_html=True)
image = Image.open('adidas-logo.png')

col1,col2=st.columns([0.1,0.9])
with col1:
    st.image(image,width=100)
    
html_title = """
    <style>
    