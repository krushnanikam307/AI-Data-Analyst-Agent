import os
import streamlit as st
import pandas as pd
from dotenv import load_dotenv

from data_analyzer import (
    load_dataset,
    get_overview,
    get_column_summary,
    answer_data_question
)
from visualization import make_chart
from gemini_helper import ask_gemini


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

load_dotenv()

st.set_page_config(
    page_title="AI Data Analyst Agent",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CUSTOM FRONTEND DESIGN - IMPROVED
# ==========================================

st.markdown("""
<style>
/* FILE UPLOADER FIX */

[data-testid="stFileUploader"] {
    background-color: #1e293b !important;
    border: 2px dashed #60a5fa !important;
    border-radius: 12px !important;
    padding: 15px !important;
}

[data-testid="stFileUploader"] section {
    background-color: #1e293b !important;
}

[data-testid="stFileUploader"] button {
    background-color: #2563eb !important;
    color: white !important;
    border-radius: 8px !important;
}

[data-testid="stFileUploader"] small,
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] label {
    color: white !important;
}

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #111827);
    color: #f8fafc;
}

/* Main Headings */
h1, h2, h3, h4 {
    color: #60a5fa !important;
    font-weight: 700 !important;
}

/* Normal Text */
p, label, span, li {
    color: #e2e8f0;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #172554, #111827);
}

/* Sidebar Text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #f1f5f9 !important;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #1e3a8a, #312e81);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #3b82f6;
    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
}

/* Metric Values */
[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-weight: bold;
}

/* Metric Labels */
[data-testid="stMetricLabel"] {
    color: #bfdbfe !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: #ffffff !important;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #1d4ed8, #6d28d9);
    transform: scale(1.02);
    color: white !important;
}

/* Text Input */
.stTextInput input {
    background-color: #1e293b !important;
    color: #ffffff !important;
    border: 1px solid #475569 !important;
    border-radius: 8px;
}

/* Input Placeholder */
.stTextInput input::placeholder {
    color: #94a3b8 !important;
}

/* Dropdown */
.stSelectbox [data-baseweb="select"] > div {
    background-color: #1e293b !important;
    color: #ffffff !important;
    border-color: #475569 !important;
}

/* Dropdown Options */
[data-baseweb="popover"] {
    background-color: #1e293b !important;
}

[data-baseweb="menu"] {
    background-color: #1e293b !important;
}

[data-baseweb="menu"] li {
    color: #ffffff !important;
}

/* Multiselect */
.stMultiSelect [data-baseweb="select"] {
    background-color: #1e293b !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
    background-color: #172554;
    padding: 10px;
    border-radius: 10px;
}

.stTabs [data-baseweb="tab"] {
    color: #bfdbfe !important;
    border-radius: 8px;
}

.stTabs [aria-selected="true"] {
    background-color: #2563eb !important;
    color: #ffffff !important;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid #475569;
    border-radius: 12px;
}

/* Slider */
.stSlider {
    color: #60a5fa !important;
}

/* Information Boxes */
[data-testid="stAlert"] {
    background-color: #1e293b;
    border-radius: 10px;
}

/* Download Button */
.stDownloadButton > button {
    background: linear-gradient(90deg, #059669, #0d9488);
    color: white !important;
    border-radius: 10px;
    border: none;
}

/* Horizontal Line */
hr {
    border-color: #334155 !important;
}

/* Footer */
footer {
    visibility: hidden;
}

/* Smooth UI */
* {
    transition: 0.2s ease;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. HEADER
# ==========================================

st.title("AI-Powered Data Analyst Agent")

st.caption(
    "Upload datasets | Explore data | Create visualizations | "
    "Ask questions using Gemini AI"
)

st.markdown("---")


# ==========================================
# 4. SIDEBAR - DATASET UPLOAD
# ==========================================

with st.sidebar:

    st.title("⚙️ Control Panel")

    st.header("📁 Upload Dataset")

    uploaded_file = st.file_uploader(
        "Choose CSV or Excel file",
        type=["csv", "xlsx", "xls"]
    )

    st.markdown("---")

    st.subheader("📂 Sample Dataset")

    st.caption(
        "You can also use sample_data/sales_data.csv"
    )


# ==========================================
# 5. LOAD DATASET
# ==========================================

if uploaded_file:

    try:

        df = load_dataset(uploaded_file)

        st.session_state["dataframe"] = df
        st.session_state["dataset_name"] = uploaded_file.name

    except Exception as exc:

        st.error(f"Could not read file: {exc}")
        st.stop()


elif "dataframe" in st.session_state:

    df = st.session_state["dataframe"]


else:

    sample_path = "sample_data/sales_data.csv"

    if os.path.exists(sample_path):

        df = pd.read_csv(sample_path)

        st.session_state["dataframe"] = df
        st.session_state["dataset_name"] = "sales_data.csv"

    else:

        st.info(
            "👈 Upload a CSV or Excel dataset using the sidebar."
        )

        st.stop()


# ==========================================
# 6. DATASET VALIDATION
# ==========================================

if df.empty:

    st.warning("The dataset is empty.")
    st.stop()


st.success(
    f"✅ Dataset loaded: {st.session_state.get('dataset_name', 'Dataset')}"
)


# ==========================================
# 7. ADVANCED INTERACTIVE FILTERS
# ==========================================

filtered_df = df.copy()

with st.sidebar:

    st.markdown("---")
    st.header("🔍 Advanced Filters")

    # 1. CATEGORY FILTER
    categorical_cols = list(
        df.select_dtypes(include=["object", "category", "bool"]).columns
    )

    if categorical_cols:

        st.subheader("📂 Category Filter")

        selected_category_col = st.selectbox(
            "Choose Category",
            ["None"] + categorical_cols
        )

        if selected_category_col != "None":

            category_values = sorted(
                df[selected_category_col]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )

            selected_values = st.multiselect(
                "Select Values",
                category_values,
                default=category_values
            )

            filtered_df = filtered_df[
                filtered_df[selected_category_col]
                .astype(str)
                .isin(selected_values)
            ]

    # 2. NUMERIC RANGE FILTER
    numeric_cols = list(
        df.select_dtypes(include="number").columns
    )

    if numeric_cols:

        st.subheader("🔢 Numeric Filter")

        selected_numeric_col = st.selectbox(
            "Choose Numeric Column",
            ["None"] + numeric_cols
        )

        if selected_numeric_col != "None":

            min_value = float(df[selected_numeric_col].min())
            max_value = float(df[selected_numeric_col].max())

            if pd.notna(min_value) and pd.notna(max_value):

                if min_value < max_value:

                    selected_range = st.slider(
                        "Select Range",
                        min_value=min_value,
                        max_value=max_value,
                        value=(min_value, max_value)
                    )

                    filtered_df = filtered_df[
                        filtered_df[selected_numeric_col].between(
                            selected_range[0],
                            selected_range[1]
                        )
                    ]

    # 3. DATE FILTER
    st.subheader("📅 Date Filter")

    date_cols = list(df.columns[
        df.columns.str.lower().str.contains(
            "date|time",
            regex=True
        )
    ])

    if date_cols:

        selected_date_col = st.selectbox(
            "Choose Date Column",
            ["None"] + date_cols
        )

        if selected_date_col != "None":

            dates = pd.to_datetime(
                df[selected_date_col],
                errors="coerce"
            )

            valid_dates = dates.dropna()

            if not valid_dates.empty:

                start_date = st.date_input(
                    "Start Date",
                    value=valid_dates.min().date(),
                    key="start_date"
                )

                end_date = st.date_input(
                    "End Date",
                    value=valid_dates.max().date(),
                    key="end_date"
                )

                if start_date <= end_date:

                    filtered_dates = pd.to_datetime(
                        filtered_df[selected_date_col],
                        errors="coerce"
                    )

                    filtered_df = filtered_df[
                        filtered_dates.between(
                            pd.Timestamp(start_date),
                            pd.Timestamp(end_date) + pd.Timedelta(days=1)
                            - pd.Timedelta(microseconds=1)
                        )
                    ]

                else:
                    st.warning("Start date must be before end date.")

    # 4. SEARCH FILTER
    st.subheader("🔎 Search Dataset")

    search_text = st.text_input(
        "Search any keyword",
        placeholder="Enter product, region, name..."
    )

    if search_text:

        mask = filtered_df.astype(str).apply(
            lambda column: column.str.contains(
                search_text,
                case=False,
                na=False,
                regex=False
            )
        ).any(axis=1)

        filtered_df = filtered_df[mask]

    # 5. TOP N FILTER
    st.subheader("🏆 Top Records")

    top_n = st.selectbox(
        "Display Records",
        ["All", "Top 5", "Top 10", "Top 20", "Top 50"]
    )

    if top_n != "All":

        limit = int(top_n.split()[1])
        filtered_df = filtered_df.head(limit)

    # 6. RESET FILTERS
    st.markdown("---")

    if st.button("🔄 Reset All Filters", use_container_width=True):

        st.rerun()

    # FILTER SUMMARY
    st.markdown("---")

    st.subheader("📊 Filter Summary")

    st.metric(
        "Filtered Records",
        len(filtered_df)
    )

    st.metric(
        "Original Records",
        len(df)
    )

    st.metric(
        "Removed Records",
        len(df) - len(filtered_df)
    )


# ==========================================
# 9. DASHBOARD METRICS
# ==========================================

st.subheader("Dashboard Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Records",
    len(filtered_df)
)

c2.metric(
    "Total Columns",
    len(filtered_df.columns)
)

c3.metric(
    "Missing Values",
    int(filtered_df.isna().sum().sum())
)

c4.metric(
    "Duplicate Rows",
    int(filtered_df.duplicated().sum())
)

st.markdown("---")


# ==========================================
# 10. APPLICATION TABS
# ==========================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Overview",
    "Explore Data",
    "Visualizations",
    "AI Data Analyst",
    "Automated EDA"
])

# ==========================================
# TAB 1: OVERVIEW
# ==========================================

with tab1:

    st.subheader("📌 Dataset Overview")

    overview = get_overview(filtered_df)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Rows", overview["rows"])

    c2.metric("Columns", overview["columns"])

    c3.metric("Missing Cells", overview["missing_cells"])

    c4.metric("Duplicate Rows", overview["duplicate_rows"])

    st.markdown("---")

    st.subheader(" Dataset Preview")

    st.dataframe(
        filtered_df.head(20),
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("Column Summary")

    st.dataframe(
        get_column_summary(filtered_df),
        use_container_width=True
    )

    # Download filtered dataset
    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Filtered Dataset",
        data=csv_data,
        file_name="filtered_dataset.csv",
        mime="text/csv"
    )


# ==========================================
# TAB 2: EXPLORE DATA
# ==========================================

with tab2:

    st.subheader("🔎 Explore Your Dataset")

    selected_col = st.selectbox(
        "Choose a column",
        list(filtered_df.columns)
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Data Type",
        str(filtered_df[selected_col].dtype)
    )

    col2.metric(
        "Unique Values",
        int(filtered_df[selected_col].nunique())
    )

    col3.metric(
        "Missing Values",
        int(filtered_df[selected_col].isna().sum())
    )

    st.markdown("---")

    if pd.api.types.is_numeric_dtype(
        filtered_df[selected_col]
    ):

        st.subheader("Statistical Summary")

        st.dataframe(
            filtered_df[selected_col]
            .describe()
            .to_frame("Statistics"),
            use_container_width=True
        )

    else:

        st.subheader("Value Distribution")

        st.dataframe(
            filtered_df[selected_col]
            .value_counts(dropna=False)
            .head(20)
            .to_frame("Count"),
            use_container_width=True
        )


# ==========================================
# TAB 3: VISUALIZATION
# ==========================================

with tab3:

    st.subheader("Interactive Data Visualization")

    chart_type = st.selectbox(
        "Select Chart Type",
        ["Bar", "Line", "Scatter", "Histogram"]
    )

    x_col = st.selectbox(
        "Select X-axis",
        list(filtered_df.columns),
        key="x_col"
    )

    numeric_cols = list(
        filtered_df.select_dtypes(include="number").columns
    )

    y_col = None

    if chart_type in ["Bar", "Line", "Scatter"]:

        if not numeric_cols:

            st.warning(
                "This chart requires a numeric column."
            )

        else:

            y_col = st.selectbox(
                "Select Y-axis",
                numeric_cols
            )

    if st.button(
        "Generate Visualization",
        type="primary"
    ):

        try:

            if chart_type in ["Bar", "Line", "Scatter"] and not numeric_cols:

                st.warning(
                    "Please upload a dataset with numeric columns."
                )

            else:

                fig = make_chart(
                    filtered_df,
                    chart_type,
                    x_col,
                    y_col
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        except Exception as exc:

            st.error(
                f"Chart could not be created: {exc}"
            )


# ==========================================
# TAB 4: AI DATA ANALYST
# ==========================================

with tab4:

    st.subheader(" AI Data Analyst")

    st.caption(
        "Ask questions about your dataset and get AI-powered answers."
    )

    st.info(
        "Example: What is the average sales? "
        "Which product has the highest revenue? "
        "Summarize this dataset."
    )

    question = st.text_input(
        "💬 Ask your question",
        placeholder="Example: What are the top 5 products?"
    )

    use_ai = st.toggle(
        "✨ Enable Gemini AI",
        value=True
    )

    if st.button(
        "Analyze Question",
        type="primary"
    ):

        if not question.strip():

            st.warning(
                "Please enter a question first."
            )

        else:

            with st.spinner(
                "🤖 AI is analyzing your dataset..."
            ):

                try:

                    local_answer = answer_data_question(
                        filtered_df,
                        question
                    )

                    if use_ai:

                        ai_answer, error = ask_gemini(
                            filtered_df,
                            question,
                            local_answer
                        )

                        if ai_answer:

                            st.success(
                                "✅ Gemini AI analysis completed!"
                            )

                            st.markdown("### 🤖 AI Answer")

                            st.markdown(ai_answer)

                        else:

                            st.error(
                                f"Gemini AI error: {error}"
                            )

                            st.info(
                                "Showing local analysis instead."
                            )

                            st.write(local_answer)

                    else:

                        st.subheader(
                            "Local Analysis Result"
                        )

                        st.write(local_answer)

                except Exception as exc:

                    st.error(
                        f"Analysis error: {exc}"
                    )



# =====================================
# AUTOMATED EDA
# =====================================

with tab5:

    st.header("Automated Exploratory Data Analysis")

    st.subheader("Dataset Information")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Rows", df.shape[0])

    with col2:
        st.metric("Total Columns", df.shape[1])

    with col3:
        st.metric("Missing Values", df.isnull().sum().sum())

    with col4:
        st.metric("Duplicate Rows", df.duplicated().sum())

    st.divider()

    st.subheader("📋 Data Types")

    dtype_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values
    })

    st.dataframe(dtype_df, use_container_width=True)

    st.divider()

    st.subheader("📈 Statistical Summary")

    st.dataframe(
        df.describe(include="all").T,
        use_container_width=True
    )

    st.divider()

    st.subheader("⚠️ Missing Values Analysis")

    missing_df = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isnull().sum().values,
        "Missing Percentage": (
            df.isnull().mean().values * 100
        ).round(2)
    })

    st.dataframe(missing_df, use_container_width=True)

    st.divider()

    st.subheader("🔍 Duplicate Records")

    st.write("Total duplicate records:", df.duplicated().sum())

    if df.duplicated().sum() > 0:
        st.dataframe(
            df[df.duplicated()],
            use_container_width=True
        )
    else:
        st.success("No duplicate records found!")