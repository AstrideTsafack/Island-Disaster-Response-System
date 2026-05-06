import os

import socket
import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st
#from streamlit-autorefresh import st_autorefresh



CONTROL_CENTER_HOST = os.environ.get("CONTROL_CENTER_HOST", "control-center")
CONTROL_CENTER_PORT = int(os.environ.get("CONTROL_CENTER_PORT", "8080"))


st.set_page_config(page_title="Real-time Island Disaster Response and Monitoring Dashboard",
                   page_icon="", layout="wide", initial_sidebar_state="expanded")

# Re-run this script every 2000 ms
st_autorefresh(interval=2000, key="data_refresh")


def fetch_data():

    client_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_server.connect(("control-center", 8080))
    print("Client connected")

    client_msg = "Hello Server"
    client_msg = str.encode(client_msg)
    client_server.sendall(client_msg)
    print("Client sent  {len(client_msg)} bytes")

    print("Client waiting for data")
    client_rcvd_data = client_server.recv(1024)
    client_server.close()
    return client_server

try:

    client_server = fetch_data()
    st.write(client_server)
except Exception as e:
    st.error(f"Could not reach control center: ",e)







