import os
import joblib
import pandas as pd
import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="Restaurant Revenue Predictor", page_icon="🍽️", layout="wide")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@st.cache_resource
def load_artifacts():
    """Load the model trained in the notebook. If it can't be loaded (e.g. library
    version mismatch), quickly retrain a model from restaurant_data.csv."""
    try:
        return (
            joblib.load(os.path.join(BASE_DIR, "model.joblib")),
            joblib.load(os.path.join(BASE_DIR, "meta.joblib")),
        )
    except Exception:
        from sklearn.compose import ColumnTransformer
        from sklearn.ensemble import GradientBoostingRegressor
        from sklearn.pipeline import Pipeline
        from sklearn.preprocessing import OneHotEncoder, StandardScaler
        df = pd.read_csv(os.path.join(BASE_DIR, "restaurant_data.csv"))
        X, y = df.drop(columns="Monthly_Revenue"), df["Monthly_Revenue"]
        cat = X.select_dtypes("object").columns.tolist()
        num = X.select_dtypes("number").columns.tolist()
        prep = ColumnTransformer([("n", StandardScaler(), num),
                                  ("c", OneHotEncoder(handle_unknown="ignore"), cat)])
        model = Pipeline([("prep", prep), ("model", GradientBoostingRegressor(random_state=42))]).fit(X, y)
        meta = {"cuisines": sorted(df["Cuisine_Type"].unique()), "locations": sorted(df["Location"].unique()),
                "best_model": "Gradient Boosting (retrained)", "r2": float("nan"), "mae": float("nan")}
        return model, meta


model, meta = load_artifacts()

st.title("🍽️ AI Restaurant Revenue Predictor")
st.caption("Predict monthly revenue from customer traffic and operational factors using a trained AI model.")

c1, c2, c3 = st.columns(3)
c1.metric("Model", meta["best_model"])
c2.metric("R² score", f"{meta['r2']:.3f}")
c3.metric("Avg error (MAE)", f"₹{meta['mae']:,.0f}")
st.divider()

with st.sidebar:
    st.header("⚙️ Restaurant details")
    cuisine = st.selectbox("Cuisine type", meta["cuisines"])
    location = st.selectbox("Location", meta["locations"])
    seats = st.slider("Seating capacity", 20, 200, 80)
    staff = st.slider("Number of staff", 4, 40, 15)
    customers = st.slider("Avg daily customers", 40, 600, 200)
    spend = st.slider("Avg spend per customer (₹)", 100, 1200, 450, step=10)
    marketing = st.slider("Monthly marketing spend (₹)", 2000, 80000, 30000, step=1000)
    rating = st.slider("Customer rating", 2.0, 5.0, 4.0, step=0.1)
    hours = st.slider("Operating hours per day", 8, 19, 12)
    promos = st.slider("Promotions per month", 0, 9, 3)
    years = st.slider("Years in business", 1, 24, 5)
    weekend = st.toggle("Open on weekends", True)
    delivery = st.toggle("Online delivery available", True)

row = pd.DataFrame([{
    "Cuisine_Type": cuisine, "Location": location, "Seating_Capacity": seats,
    "Number_of_Staff": staff, "Avg_Daily_Customers": customers, "Avg_Spend_Per_Customer": spend,
    "Marketing_Spend": marketing, "Customer_Rating": rating, "Operating_Hours": hours,
    "Weekend_Open": int(weekend), "Has_Online_Delivery": int(delivery),
    "Promotions_Per_Month": promos, "Years_in_Business": years,
}])

pred = float(model.predict(row)[0])

left, right = st.columns([1, 1.2])
with left:
    st.subheader("📈 Predicted monthly revenue")
    st.markdown(f"<h1 style='color:#2a9d8f'>₹{pred:,.0f}</h1>", unsafe_allow_html=True)
    st.write(f"≈ **₹{pred*12:,.0f}** per year")
    st.write(f"Revenue per seat: **₹{pred/seats:,.0f}** / month")

with right:
    st.subheader("🔍 What-if: customers vs revenue")
    sweep = pd.concat([row.assign(Avg_Daily_Customers=c) for c in range(40, 601, 40)], ignore_index=True)
    sweep["Predicted"] = model.predict(sweep)
    fig = go.Figure(go.Scatter(x=sweep["Avg_Daily_Customers"], y=sweep["Predicted"],
                               mode="lines+markers", line=dict(color="#2a9d8f", width=3)))
    fig.add_trace(go.Scatter(x=[customers], y=[pred], mode="markers",
                             marker=dict(size=14, color="#e76f51"), name="Your input"))
    fig.update_layout(xaxis_title="Avg daily customers", yaxis_title="Revenue (₹)",
                      showlegend=False, margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)

with st.expander("See input data"):
    st.dataframe(row)
