import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Real-time Island Disaster Response and Monitoring Dashboard",
                   page_icon="", layout="wide", initial_sidebar_state="expanded")

def fetch_data():
    """
    Fetch data from Control center API
    :return:
    """

def create_socket():

    client_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_server.connect(("control-center", 8080))
    print("Client connected")

    client_msg = "Hello Server"
    client_msg = str.encode(client_msg)
    client_server.sendall(client_msg)
    print("Client sent" + len(client_msg))

    print("Client waiting for data")
    client_rcvd_data = client_server.recv(1024)
    client_server.close()
    return client_server








st.rerun()
