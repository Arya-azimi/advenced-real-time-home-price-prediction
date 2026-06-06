import streamlit as st
import pandas as pd
import joblib

# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="AI House Price Predictor",
    page_icon="🏡",
    layout="wide"
)

# =========================================
# CUSTOM CSS
# =========================================

st.markdown("""
<style>

.main {
    background-color: #0f1117;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3, h4 {
    color: white;
}

p {
    color: #9ca3af;
}

.card {
    background-color: #1c1f26;
    padding: 30px;
    border-radius: 20px;
    border: 1px solid #2e3440;
    margin-bottom: 20px;
}

.metric-card {
    background: linear-gradient(
        135deg,
        #111827,
        #1f2937
    );

    padding: 40px;
    border-radius: 20px;
    text-align: center;
    border: 1px solid #374151;
    margin-top: 20px;
}

.metric-title {
    font-size: 20px;
    color: #9ca3af;
    margin-bottom: 10px;
}

.metric-value {
    font-size: 48px;
    font-weight: bold;
    color: #22c55e;
}

.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 12px;
    height: 55px;
    font-size: 18px;
    font-weight: bold;
    border: none;
}

.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# =========================================
# LOAD MODEL
# =========================================

model = joblib.load("../models/house_price_model.pkl")

# =========================================
# HEADER
# =========================================

st.title("🏡 AI House Price Prediction System")

st.markdown("""
Analyze real estate values using advanced machine learning models trained on housing market data.
""")

# =========================================
# FORM CARD
# =========================================

st.markdown(
    '<div class="card">',
    unsafe_allow_html=True
)

left, right = st.columns(2)

# =========================================
# LEFT SIDE
# =========================================

with left:
    overall_qual = st.slider(
        "Property Quality",
        1,
        10,
        5
    )

    gr_liv_area = st.number_input(
        "Living Area (sqft)",
        500,
        5000,
        1500
    )

    garage_cars = st.slider(
        "Garage Capacity",
        0,
        5,
        2
    )

    total_bsmt_sf = st.number_input(
        "Basement Area (sqft)",
        0,
        4000,
        800
    )

    full_bath = st.slider(
        "Full Bathrooms",
        0,
        5,
        2
    )

# =========================================
# RIGHT SIDE
# =========================================

with right:
    year_built = st.slider(
        "Year Built",
        1900,
        2025,
        2005
    )

    tot_rooms = st.slider(
        "Total Rooms",
        2,
        15,
        7
    )

    lot_area = st.number_input(
        "Lot Area",
        1000,
        50000,
        8000
    )

    house_style_ui = st.selectbox(
        "House Style",
        [
            "Single Story",
            "Two Story",
            "One and Half Story",
            "Split Level"
        ]
    )

    style_mapping = {

        "Single Story": "1Story",

        "Two Story": "2Story",

        "One and Half Story": "1.5Fin",

        "Split Level": "SLvl"
    }

    house_style = style_mapping[
        house_style_ui
    ]

st.markdown(
    '</div>',
    unsafe_allow_html=True
)

# =========================================
# PREDICT BUTTON
# =========================================

predict_btn = st.button(
    "Predict House Price",
    use_container_width=True
)

# =========================================
# PREDICTION
# =========================================

if predict_btn:

    input_data = pd.DataFrame({

        "OverallQual": [overall_qual],

        "GrLivArea": [gr_liv_area],

        "GarageCars": [garage_cars],

        "TotalBsmtSF": [total_bsmt_sf],

        "FullBath": [full_bath],

        "YearBuilt": [year_built],

        "TotRmsAbvGrd": [tot_rooms],

        "LotArea": [lot_area],

        "HouseStyle": [house_style]
    })

    # =========================================
    # LOAD TRAIN DATA
    # =========================================

    train_df = pd.read_csv(
        "../data/train.csv"
    )

    all_columns = train_df.drop(
        ["SalePrice"],
        axis=1
    ).columns

    # =========================================
    # FILL MISSING COLUMNS
    # =========================================

    for col in all_columns:

        if col not in input_data.columns:

            if pd.api.types.is_numeric_dtype(
                    train_df[col]
            ):

                input_data[col] = (
                    train_df[col]
                    .median()
                )

            else:

                input_data[col] = (
                    train_df[col]
                    .mode()[0]
                )

    input_data = input_data[
        all_columns
    ]

    # =========================================
    # PREDICT
    # =========================================

    prediction = model.predict(
        input_data
    )[0]

    # =========================================
    # RESULT CARD
    # =========================================

    st.markdown(f"""
    <div class="metric-card">
            Estimated House Price
            ${prediction:,.0f}
    </div>
    """, unsafe_allow_html=True)

    # =========================================
    # AI INSIGHTS
    # =========================================

    st.markdown("## AI Insights")

    if overall_qual >= 8:
        st.success(
            "High property quality significantly increased the estimated price."
        )

    if garage_cars >= 3:
        st.info(
            "Large garage capacity positively affected the valuation."
        )

    if year_built >= 2015:
        st.info(
            "Recently built properties tend to have higher market value."
        )

    if lot_area >= 15000:
        st.info(
            "Large lot area contributed positively to the prediction."
        )

    if overall_qual <= 4:
        st.warning(
            "Low construction quality reduced the estimated property value."
        )

    st.balloons()
