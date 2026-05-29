import streamlit as st
import pandas as pd
import re
from datetime import date
from database import init_db, add_patient, get_all_patients, get_patient_by_id, update_patient, delete_patient
from ai_prediction import get_health_prediction

init_db()

st.set_page_config(page_title="MIRA Health Predictor", page_icon="🏥", layout="wide")
 
st.title("🏥 MIRA — Medical Intelligence Robotic Automation")
st.caption("Built by SANDHYA ❤  | Junior AI/ML Developer Task 1")

menu = st.sidebar.selectbox("Navigation", [
    "🏠 Home",
    "➕ Add Patient",
    "📋 View All Patients",
    "✏️ Update Patient",
    "🗑️ Delete Patient"
])

def show_prediction(remarks):
    lines = remarks.strip().split("\n")
    risk_label = ""
    description = ""
    for line in lines:
        if line.startswith("RISK:"):
            risk_label = line.replace("RISK:", "").strip()
        elif line.startswith("DESCRIPTION:"):
            description = line.replace("DESCRIPTION:", "").strip()

    if not risk_label:
        st.info(f"**AI Prediction:** {remarks}")
        return

    if "HIGH" in risk_label:
        st.error(f"🔴 {risk_label}")
    elif "MODERATE" in risk_label:
        st.warning(f"🟡 {risk_label}")
    else:
        st.success(f"🟢 {risk_label}")

    if description:
        st.info(f"**Assessment:** {description}")
if menu == "🏠 Home":
    st.header("Welcome to MIRA")
    st.write("""
    **MIRA (Medical Intelligence Robotic Automation)** is an AI-powered 
    health prediction platform that analyses patient blood test results 
    and generates intelligent health risk assessments.
    """)
    st.subheader("How it works")
    st.write("1. Enter patient details and blood test values")
    st.write("2. Click Predict & Save")
    st.write("3. MIRA calls the Groq AI API to analyse the values")
    st.write("4. A health risk level (Normal / Moderate / High) is generated")
    st.write("5. The result is saved to the database for future reference")
    st.info("⚠️ This tool is for informational purposes only. Always consult a qualified doctor.")

    total = len(get_all_patients())
    st.metric("Total Patients in Database", total)

# ── ADD PATIENT ──────────────────────────────────────────
if menu == "➕ Add Patient":
    st.header("Add New Patient")

    with st.form("add_form"):
        full_name = st.text_input("Full Name")
        dob = st.date_input("Date of Birth", min_value=date(1900, 1, 1), max_value=date.today())
        email = st.text_input("Email Address")
        glucose = st.number_input("Glucose (mg/dL)", min_value=0.0, format="%.2f")
        haemoglobin = st.number_input("Haemoglobin (g/dL)", min_value=0.0, format="%.2f")
        cholesterol = st.number_input("Cholesterol (mg/dL)", min_value=0.0, format="%.2f")
        submitted = st.form_submit_button("🔍 Predict & Save")

    if submitted:
        errors = []
        if not full_name.strip():
            errors.append("Full Name is required.")
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            errors.append("Enter a valid email address.")
        if glucose <= 0 or haemoglobin <= 0 or cholesterol <= 0:
            errors.append("Blood test values must be greater than 0.")

        if errors:
            for e in errors:
                st.error(e)
        else:
            with st.spinner("🤖 Getting AI health prediction..."):
                remarks = get_health_prediction(glucose, haemoglobin, cholesterol)
            add_patient(full_name, str(dob), email, glucose, haemoglobin, cholesterol, remarks)
            st.success(f"✅ Patient '{full_name}' added successfully!")
            show_prediction(remarks)

# ── VIEW ALL PATIENTS ────────────────────────────────────
elif menu == "📋 View All Patients":
    st.header("All Patient Records")
    patients = get_all_patients()

    if not patients:
        st.warning("No records found. Add a patient first.")
    else:
        df = pd.DataFrame(patients, columns=["ID", "Full Name", "DOB", "Email", "Glucose", "Haemoglobin", "Cholesterol", "Remarks"])
        st.dataframe(df, use_container_width=True)
        st.caption(f"Total records: {len(patients)}")

# ── UPDATE PATIENT ───────────────────────────────────────
elif menu == "✏️ Update Patient":
    st.header("Update Patient Record")
    patients = get_all_patients()

    if not patients:
        st.warning("No records found.")
    else:
        patient_ids = {f"{p[1]} (ID: {p[0]})": p[0] for p in patients}
        selected = st.selectbox("Select Patient to Update", list(patient_ids.keys()))
        pid = patient_ids[selected]
        patient = get_patient_by_id(pid)

        with st.form("update_form"):
            full_name = st.text_input("Full Name", value=patient[1])
            dob = st.date_input("Date of Birth", value=date.fromisoformat(patient[2]), min_value=date(1900, 1, 1), max_value=date.today())
            email = st.text_input("Email Address", value=patient[3])
            glucose = st.number_input("Glucose (mg/dL)", value=float(patient[4]), min_value=0.0, format="%.2f")
            haemoglobin = st.number_input("Haemoglobin (g/dL)", value=float(patient[5]), min_value=0.0, format="%.2f")
            cholesterol = st.number_input("Cholesterol (mg/dL)", value=float(patient[6]), min_value=0.0, format="%.2f")
            update_btn = st.form_submit_button("🔄 Re-Predict & Update")

        if update_btn:
            errors = []
            if not full_name.strip():
                errors.append("Full Name is required.")
            if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
                errors.append("Enter a valid email address.")
            if glucose <= 0 or haemoglobin <= 0 or cholesterol <= 0:
                errors.append("Blood test values must be greater than 0.")

            if errors:
                for e in errors:
                    st.error(e)
            else:
                with st.spinner("🤖 Getting updated AI prediction..."):
                    remarks = get_health_prediction(glucose, haemoglobin, cholesterol)
                update_patient(pid, full_name, str(dob), email, glucose, haemoglobin, cholesterol, remarks)
                st.success("✅ Patient record updated successfully!")
                show_prediction(remarks)

# ── DELETE PATIENT ───────────────────────────────────────
elif menu == "🗑️ Delete Patient":
    st.header("Delete Patient Record")
    patients = get_all_patients()

    if not patients:
        st.warning("No records found.")
    else:
        patient_ids = {f"{p[1]} (ID: {p[0]})": p[0] for p in patients}
        selected = st.selectbox("Select Patient to Delete", list(patient_ids.keys()))
        pid = patient_ids[selected]

        patient = get_patient_by_id(pid)
        st.write(f"**Name:** {patient[1]}")
        st.write(f"**DOB:** {patient[2]}")
        st.write(f"**Email:** {patient[3]}")
        st.write(f"**Glucose:** {patient[4]} | **Haemoglobin:** {patient[5]} | **Cholesterol:** {patient[6]}")

        st.warning(f"⚠️ Are you sure you want to delete **{selected}**? This cannot be undone.")
        if st.button("🗑️ Confirm Delete", type="primary"):
            delete_patient(pid)
            st.success("✅ Patient record deleted successfully!")
            st.rerun()