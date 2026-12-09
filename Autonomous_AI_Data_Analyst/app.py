import streamlit as st
import pandas as pd
from pathlib import Path
from src.data_profiler import profile_dataframe

st.set_page_config(page_title="Autonomous AI Data Analyst", page_icon="📊", layout="wide")

st.title("🤖 Autonomous AI Data Analyst")
st.caption("Starter Module 1: Dataset Upload & Automatic Profiling")
st.info("This first version performs deterministic data profiling. AI agents, natural-language analysis and prediction will be added in later modules.")

uploaded_file = st.file_uploader("Upload a CSV or Excel file", type=["csv", "xlsx", "xls"])

if uploaded_file is None:
    st.subheader("Try the sample dataset")
    sample_path = Path(__file__).resolve().parent / "data" / "sample_sales.csv"
    try:
        df = pd.read_csv(sample_path)
        st.success("Sample dataset loaded.")
    except Exception:
        st.warning("Upload a CSV or Excel file to begin.")
        st.stop()
else:
    try:
        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
    except Exception as exc:
        st.error(f"Could not read this file: {exc}")
        st.stop()

if df.empty:
    st.error("The uploaded dataset has no rows.")
    st.stop()

profile = profile_dataframe(df)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Rows", f"{profile['rows']:,}")
c2.metric("Columns", f"{profile['columns']:,}")
c3.metric("Duplicate rows", f"{profile['duplicate_rows']:,}")
c4.metric("Missing cells", f"{profile['missing_cells']:,}")

st.subheader("Dataset preview")
st.dataframe(df.head(20), use_container_width=True)

left, right = st.columns(2)

with left:
    st.subheader("Column information")
    st.dataframe(pd.DataFrame(profile["column_details"]), use_container_width=True)

with right:
    st.subheader("Missing values by column")
    missing_df = pd.DataFrame(profile["missing_by_column"])
    if not missing_df.empty:
        st.bar_chart(missing_df.set_index("column")["missing_count"])
    else:
        st.write("No columns found.")

st.subheader("Numeric summary")
numeric = df.select_dtypes(include="number")
if not numeric.empty:
    st.dataframe(numeric.describe().T, use_container_width=True)
else:
    st.write("No numeric columns detected.")

st.subheader("Automatic observations")
observations = []
if profile["missing_cells"] > 0:
    observations.append(f"Dataset contains {profile['missing_cells']} missing cells. Review these before analysis.")
else:
    observations.append("No missing cells were detected.")
if profile["duplicate_rows"] > 0:
    observations.append(f"{profile['duplicate_rows']} duplicate rows were detected.")
else:
    observations.append("No duplicate rows were detected.")
observations.append(f"The dataset contains {len(numeric.columns)} numeric column(s) suitable for numerical analysis.")
for item in observations:
    st.write("• " + item)

st.download_button(
    "Download profiling summary (JSON)",
    data=__import__("json").dumps(profile, indent=2, default=str),
    file_name="dataset_profile.json",
    mime="application/json",
)

st.success("Module 1 completed: file upload, dataset preview and automatic profiling are working.")