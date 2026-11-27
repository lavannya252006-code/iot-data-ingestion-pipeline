import streamlit as st
import pandas as pd
import json
import time
import random
import sqlite3
from pathlib import Path
from datetime import datetime

from schema_manager import detect_schema_drift
from transformation import transform_data
from validation import validate_data
from storage import save_data
from monitoring import log_schema_change, log_data_error, log_success

st.set_page_config(page_title="IoT Pipeline", page_icon="📡", layout="wide")

PROJECT = Path(__file__).resolve().parent
DB = PROJECT / "iot_data.db"
LOG = PROJECT / "pipeline.log"

st.title("📡 IoT Real-Time Data Ingestion Pipeline")
st.caption("Live monitoring and data processing dashboard")

if "running" not in st.session_state:
    st.session_state.running = False

if "processed" not in st.session_state:
    st.session_state.processed = 0

if "valid" not in st.session_state:
    st.session_state.valid = 0

if "invalid" not in st.session_state:
    st.session_state.invalid = 0

col1, col2 = st.columns(2)

with col1:
    if st.button("▶ Start Pipeline"):
        st.session_state.running = True

with col2:
    if st.button("⏹ Stop Pipeline"):
        st.session_state.running = False

st.write("Pipeline status:", "🟢 Running" if st.session_state.running else "🔴 Stopped")

def get_records():
    if DB.exists():
        conn = sqlite3.connect(DB)
        data = pd.read_sql_query("SELECT * FROM sensor_data", conn)
        conn.close()
        return data
    return pd.DataFrame()

@st.fragment(run_every="3s")
def live_dashboard():

    if st.session_state.running:
        sensor = {
            "device_id": "D" + str(random.randint(100, 999)),
            "temperature": random.randint(20, 40),
            "humidity": random.randint(30, 90),
            "timestamp": str(datetime.now()),
            "battery_level": random.randint(50, 100)
        }

        st.session_state.processed += 1

        new_fields, missing_fields = detect_schema_drift(sensor)

        if new_fields or missing_fields:
            log_schema_change("Schema changed: " + str(new_fields))

        transformed = transform_data(sensor)

        if validate_data(transformed):
            save_data(transformed)
            log_success("Data stored for " + sensor["device_id"])
            st.session_state.valid += 1
        else:
            log_data_error("Invalid data: " + sensor["device_id"])
            st.session_state.invalid += 1

        st.success("New sensor event processed: " + sensor["device_id"])

    records = get_records()

    a, b, c, d = st.columns(4)
    a.metric("Events Processed", st.session_state.processed)
    b.metric("Valid Events", st.session_state.valid)
    c.metric("Invalid Events", st.session_state.invalid)
    d.metric("Stored Records", len(records))

    st.divider()
    st.subheader("📊 Live Sensor Data")

    if not records.empty:
        st.dataframe(records.tail(20), use_container_width=True)
        st.subheader("Temperature Readings")
        st.line_chart(records.tail(20).set_index("device_id")["temperature"])
        st.subheader("Humidity Readings")
        st.line_chart(records.tail(20).set_index("device_id")["humidity"])
    else:
        st.info("Waiting for sensor data...")

    st.divider()
    st.subheader("⚠️ Pipeline Monitoring")

    if LOG.exists():
        st.text_area("Pipeline Logs", LOG.read_text(errors="replace"), height=200)
    else:
        st.info("No monitoring logs yet.")

live_dashboard()
