import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Hormonal Health System", layout="wide")

st.title("🧬 Women Hormonal Health Analysis System")

st.write("Upload patient data CSV file")

# --- FILE UPLOAD ---
uploaded_file = st.file_uploader("Choose CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("📊 Input Data")
    st.dataframe(df)

    # --- LOAD FINAL DATA ---
    final_df = pd.read_csv("project_data/processed/final_clustered_dataset.csv")

    results = []

    for i in range(len(df)):
        patient = final_df.iloc[i]

        # --- SAVE RESULT ---
        result = {
            "PCOS Risk": patient["pcos_risk"],
            "Thyroid Risk": patient["thyroid_risk"],
            "Stress Impact": patient["stress_level"],
            "Fibroid Risk": patient["fibroid_risk"],
            "Life Stage": patient["life_stage"],
            "Cluster": patient["cluster_label"]
        }
        results.append(result)

        # --- DISPLAY FORMATTED REPORT ---
        st.markdown(f"""
        ## 🧾 Patient {i+1} Analysis

        ### 🧬 Patient Health Analysis

        **Hormonal Stability Index:** {round(patient['hormonal_stability_index'],2)} / 100  
        **Cycle Irregularity:** {round(patient['cycle_irregularity'],2)} %

        ---
        ### ⚠️ Risk Assessment
        - **PCOS Risk:** {patient['pcos_risk']}
        - **Thyroid Risk:** {patient['thyroid_risk']}
        - **Stress Impact:** {patient['stress_level']}
        - **Fibroid Risk:** {patient['fibroid_risk']}

        ---
        ### 🔍 Key Observations
        - Stress Score: {patient['stress_score']}
        - Sleep Hours: {patient['sleep_hours']}
        - Cycle Variability: {patient['cycle_variability']}
        - BMI: {patient['bmi']}

        ---
        ### 🔮 Forecast (Next 6 Months)
        - Hormonal imbalance may increase
        - Cycle irregularity may change
        - Risk trends may vary

        ---
        ### 📌 Additional Info
        - **Life Stage:** {patient['life_stage']}
        - **Cluster Group:** {patient['cluster_label']}

        ---
        ⚠️ *This is a predictive risk analysis, not a medical diagnosis.*
        """)

        # --- IMAGE DISPLAY ---
        if patient["fibroid_risk"] == "HIGH":
            img_path = "project_data/images/uterus_reference_images/abnormal"
        else:
            img_path = "project_data/images/uterus_reference_images/normal"

        if os.path.exists(img_path):
            images = os.listdir(img_path)
            if images:
                st.image(os.path.join(img_path, images[0]), caption="Reference Image")

    # --- SAVE OUTPUT ---
    output_df = pd.DataFrame(results)
    os.makedirs("outputs", exist_ok=True)
    output_path = "outputs/output_results.csv"
    output_df.to_csv(output_path, index=False)

    st.success(f"✅ Output saved to {output_path}")