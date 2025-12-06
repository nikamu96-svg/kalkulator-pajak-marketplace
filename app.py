import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GROK_API_KEY")

st.set_page_config(page_title="AI Kalkulator Pajak", page_icon="💰")

st.title("💰 AI Kalkulator Pajak – Powered by Grok")

penghasilan = st.number_input("Masukkan jumlah penghasilan per tahun (Rp):", min_value=0)
ptkp = st.number_input("Masukkan PTKP (Rp):", min_value=0, value=54000000)

if st.button("Hitung Pajak"):
    pkp = max(0, penghasilan - ptkp)

    # Ai meminta penjelasan + rumus
    prompt = f"""
    Hitung PPh 21 Indonesia dengan penghasilan {penghasilan} dan PTKP {ptkp}.
    PKP = penghasilan - PTKP.
    Tampilkan:
    1. PKP
    2. Perhitungan PPh 21 per lapisan tarif
    3. Total pajak terutang
    4. Penjelasan singkat
    """

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "grok-beta",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post("https://api.x.ai/v1/chat/completions", json=data, head
