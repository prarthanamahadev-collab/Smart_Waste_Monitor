import streamlit as st
import sqlite3
import pandas as pd
import os
from PIL import Image
import folium
from streamlit_folium import st_folium
from database import init_db

init_db()
st.set_page_config(page_title="CleanCity Waste Monitor", layout="wide")

menu = st.sidebar.radio("Select Portal", ["Citizen Portal", "Municipal Admin Dashboard"])

if menu == "Citizen Portal":
    st.title("♻️ Report Uncollected Garbage")
    
    with st.form("report_form", clear_on_submit=True):
        name = st.text_input("Your Name")
        ward = st.selectbox("Select Ward / Area", ["Ward 1 - Gandhi Nagar", "Ward 2 - MG Road", "Ward 3 - Bus Stand", "Ward 4 - College Road"])
        waste_type = st.selectbox("Waste Category", ["Overflowing Bin", "Open Dumping", "Wet/Organic Waste", "Construction Debris"])
        
        col1, col2 = st.columns(2)
        lat = col1.number_input("Latitude (GPS)", value=13.3409, format="%.5f")
        lon = col2.number_input("Longitude (GPS)", value=77.1010, format="%.5f")
        
        photo = st.file_uploader("Upload or Capture Garbage Photo", type=["jpg", "png", "jpeg"])
        submitted = st.form_submit_button("Submit Complaint")
        
        if submitted and photo and name:
            file_path = os.path.join("uploads", photo.name)
            with open(file_path, "wb") as f:
                f.write(photo.getbuffer())
            
            conn = sqlite3.connect("waste_reports.db")
            c = conn.cursor()
            c.execute("INSERT INTO complaints (citizen_name, ward, waste_type, latitude, longitude, photo_path) VALUES (?, ?, ?, ?, ?, ?)",
                      (name, ward, waste_type, lat, lon, file_path))
            conn.commit()
            conn.close()
            st.success("Complaint submitted! Track your status below.")

    st.subheader("📋 Track Complaint Status")
    conn = sqlite3.connect("waste_reports.db")
    df = pd.read_sql_query("SELECT id AS Ticket_ID, citizen_name, ward, waste_type, status, timestamp FROM complaints ORDER BY id DESC", conn)
    conn.close()
    st.dataframe(df, use_container_width=True)

elif menu == "Municipal Admin Dashboard":
    st.title("🚛 Municipal Sanitation Monitoring Dashboard")
    conn = sqlite3.connect("waste_reports.db")
    df = pd.read_sql_query("SELECT * FROM complaints", conn)
    
    # KPI Metrics
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Complaints", len(df))
    c2.metric("Pending", len(df[df['status'] == 'Pending']))
    c3.metric("Resolved", len(df[df['status'] == 'Resolved']))
    
    # Interactive Hotspot Map
    st.subheader("🗺️ Geo-Tagged Waste Hotspots")
    m = folium.Map(location=[13.3409, 77.1010], zoom_start=13)
    for _, row in df.iterrows():
        color = "green" if row['status'] == "Resolved" else "red"
        folium.Marker(
            [row['latitude'], row['longitude']],
            popup=f"#{row['id']} - {row['waste_type']} ({row['status']})",
            icon=folium.Icon(color=color)
        ).add_to(m)
    st_folium(m, width=900, height=400)
    
    # Update Status & Inspect Photo
    st.subheader("🔧 Update Ticket Status")
    if not df.empty:
        ticket_id = st.selectbox("Select Ticket ID", df['id'].tolist())
        selected_row = df[df['id'] == ticket_id].iloc[0]
        
        col_img, col_act = st.columns(2)
        if os.path.exists(selected_row['photo_path']):
            col_img.image(selected_row['photo_path'], caption=f"{selected_row['waste_type']} - {selected_row['ward']}", width=300)
        
        new_status = col_act.selectbox("Change Status To", ["Pending", "Assigned to Truck", "Resolved"])
        if col_act.button("Update Status"):
            c = conn.cursor()
            c.execute("UPDATE complaints SET status = ? WHERE id = ?", (new_status, ticket_id))
            conn.commit()
            st.success(f"Ticket #{ticket_id} updated to {new_status}!")
            st.rerun()
    conn.close()
