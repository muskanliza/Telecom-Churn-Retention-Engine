"""Telecom Churn Risk Calculator - Streamlit web app.

Run from the project root:  streamlit run app/app.py
The app only uses the saved pipeline (model/model.pkl) and its settings (model/model_meta.json).
"""
import json
import math
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

# app/app.py -> project root -> model/ (works from any working directory)
MODEL_DIR = Path(__file__).resolve().parent.parent / "model"
MAX_TOTAL = 20000.0

st.set_page_config(page_title="Telecom Churn Risk Calculator", page_icon="📶", layout="wide")


@st.cache_resource
def load_artifacts():
    """Load the trained pipeline and its metadata once per server process."""
    model = joblib.load(MODEL_DIR / "model.pkl")
    meta = json.loads((MODEL_DIR / "model_meta.json").read_text())
    return model, meta


def risk_category(probability, meta):
    """Low is below the decision threshold, so Low always means 'not churn'."""
    if probability >= meta["high_risk_threshold"]:
        return "High"
    if probability >= meta["decision_threshold"]:
        return "Medium"
    return "Low"


def display_probability(probability, meta):
    """One decimal place, never rounded up across a risk boundary."""
    shown = round(probability, 3)
    for boundary in (meta["decision_threshold"], meta["high_risk_threshold"]):
        if probability < boundary <= shown:
            shown = boundary - 0.001
    return f"{shown:.1%}"


def validate(customer, meta):
    """Return (errors, warnings). Errors block the prediction."""
    errors, warnings = [], []
    tenure, monthly, total = (customer[k] for k in ("tenure", "MonthlyCharges", "TotalCharges"))
    low, high = meta["min_monthly"], meta["max_monthly"]
    if monthly is None or total is None:
        return ["Please enter both Monthly Charges and Total Charges."], warnings
    if not math.isfinite(monthly) or not low <= monthly <= high:
        errors.append(f"Monthly Charges must be between ${low:,.2f} and ${high:,.2f} "
                      "(the range the model learned from).")
    if not math.isfinite(total) or not 0 <= total <= MAX_TOTAL:
        errors.append(f"Total Charges must be between $0 and ${MAX_TOTAL:,.0f}.")
    if errors:
        return errors, warnings
    if customer["PhoneService"] == "No" and customer["InternetService"] == "No":
        errors.append("Select at least one service: a customer needs Phone Service or Internet Service.")
    if customer["PhoneService"] == "No" and customer["InternetService"] == "Fiber optic":
        warnings.append("The training data has no fibre customers without phone service, "
                        "so treat this estimate with extra caution.")
    if tenure == 0 and total > 0:
        errors.append("A customer with 0 months of tenure should have Total Charges of 0.")
    if tenure > 0 and total <= 0:
        errors.append("Total Charges must be above 0 for a customer with tenure.")
    if tenure > 0 and total > 0 and abs(total - tenure * monthly) > 0.30 * tenure * monthly:
        warnings.append(
            f"Total Charges differs by more than 30% from tenure × monthly charges "
            f"(about {tenure * monthly:,.2f}). Please check the account record."
        )
    if tenure == 0:
        warnings.append(
            "Brand-new customer: the training data has very few customers with 0 months, "
            "and none of them had churned. Treat this estimate with extra caution."
        )
    return errors, warnings


def recommendations(customer, risk):
    """Business rules for the agent. These are suggestions, not proven causal effects."""
    main = {
        "Low": "Continue regular engagement. No special offer is needed.",
        "Medium": "Offer personalised engagement and a service-support check-in.",
        "High": "Contact soon and consider a targeted retention incentive or discount.",
    }[risk]
    if risk == "Low":
        return main, []
    tips = []
    if customer["Contract"] == "Month-to-month":
        tips.append("Discuss a one-year or two-year plan with a loyalty benefit.")
    if customer["tenure"] <= 12:
        tips.append("New customer: arrange an onboarding follow-up call.")
    if customer["TechSupport"] == "No":
        tips.append("Offer a trial of Tech Support.")
    if customer["OnlineSecurity"] == "No":
        tips.append("Offer a trial of Online Security.")
    if customer["PaymentMethod"] == "Electronic check":
        tips.append("Invite the customer to switch to automatic payment.")
    if customer["InternetService"] == "Fiber optic":
        tips.append("Ask about fibre service quality and whether the plan price feels fair.")
    return main, tips


def yes_no(label, default="No", **kwargs):
    return st.selectbox(label, ["No", "Yes"], index=["No", "Yes"].index(default), **kwargs)


def collect_inputs(meta):
    """Draw the input widgets and return one customer as a dictionary."""
    c = {}
    profile, services, account = st.columns(3, gap="large")

    with profile:
        st.subheader("Customer profile")
        c["gender"] = st.selectbox("Gender", ["Female", "Male"])
        c["SeniorCitizen"] = yes_no("Senior Citizen")
        c["Partner"] = yes_no("Partner")
        c["Dependents"] = yes_no("Dependents")
        c["tenure"] = st.slider("Tenure (months)", 0, meta["max_tenure"], 12)

    with services:
        st.subheader("Services")
        c["PhoneService"] = yes_no("Phone Service", "Yes")
        if c["PhoneService"] == "Yes":
            c["MultipleLines"] = yes_no("Multiple Lines")
        else:
            c["MultipleLines"] = "No phone service"
        c["InternetService"] = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"], index=1)
        addons = {
            "OnlineSecurity": "Online Security",
            "OnlineBackup": "Online Backup",
            "DeviceProtection": "Device Protection",
            "TechSupport": "Tech Support",
            "StreamingTV": "Streaming TV",
            "StreamingMovies": "Streaming Movies",
        }
        if c["InternetService"] == "No":
            st.caption("No internet service, so internet add-ons do not apply.")
            c.update({name: "No internet service" for name in addons})
        else:
            left, right = st.columns(2)
            for i, (name, label) in enumerate(addons.items()):
                with left if i % 2 == 0 else right:
                    c[name] = yes_no(label)

    with account:
        st.subheader("Contract and billing")
        c["Contract"] = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
        c["PaperlessBilling"] = yes_no("Paperless Billing", "Yes")
        c["PaymentMethod"] = st.selectbox(
            "Payment Method",
            ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"],
        )
        # No min/max on the widgets: they would keep the previous value when a number
        # out of range is typed. validate() checks the range instead.
        c["MonthlyCharges"] = st.number_input("Monthly Charges ($)", value=70.0, step=1.0)
        if st.checkbox("Auto-estimate Total Charges", value=True):
            c["TotalCharges"] = round(c["tenure"] * (c["MonthlyCharges"] or 0), 2)
            st.caption(f"Tenure × monthly charges = ${c['TotalCharges']:,.2f}")
        else:
            c["TotalCharges"] = st.number_input("Total Charges ($)", value=840.0, step=10.0)
    return c


def show_result(customer, model, meta):
    errors, warnings = validate(customer, meta)
    for message in errors:
        st.error(message)
    if errors:
        return
    for message in warnings:
        st.warning(message)

    # Same column names and order as in training
    row = pd.DataFrame([customer])[meta["feature_columns"]]
    probability = float(model.predict_proba(row)[0, 1])
    risk = risk_category(probability, meta)
    will_churn = probability >= meta["decision_threshold"]

    st.divider()
    a, b, c = st.columns(3)
    a.metric("Churn probability", display_probability(probability, meta))
    b.metric("Predicted class", "Likely to churn" if will_churn else "Likely to stay")
    c.metric("Risk category", f"{ {'Low': '🟢', 'Medium': '🟠', 'High': '🔴'}[risk]} {risk}")
    st.progress(probability)

    main, tips = recommendations(customer, risk)
    box = {"Low": st.success, "Medium": st.warning, "High": st.error}[risk]
    box(f"**Recommended action:** {main}")
    if tips:
        st.markdown("**Things to discuss with this customer**")
        st.markdown("\n".join(f"- {tip}" for tip in tips))


def main():
    try:
        model, meta = load_artifacts()
    except Exception as error:  # missing file or incompatible library version
        st.error("The model could not be loaded. Check that model.pkl and model_meta.json are in the model/ "
                 f"folder and that the versions in requirements.txt are installed. ({type(error).__name__})")
        st.stop()
    st.title("📶 Telecom Churn Risk Calculator")
    st.write("Enter the customer's details, then press **Predict churn risk**.")

    with st.sidebar:
        st.header("How to read the result")
        t, h = meta["decision_threshold"], meta["high_risk_threshold"]
        st.markdown(
            f"🟢 **Low**: below {t:.0%}\n\n🟠 **Medium**: {t:.0%} to below {h:.0%}\n\n"
            f"🔴 **High**: {h:.0%} or more"
        )
        st.caption(f"Customers at {t:.0%} or more are classed as likely to churn.")
        st.info(
            "Predictions are statistical estimates based on a public sample dataset, "
            "not guaranteed outcomes. Use them together with your own judgement."
        )

    customer = collect_inputs(meta)
    if st.button("Predict churn risk", type="primary", width="stretch"):
        show_result(customer, model, meta)
    st.caption("Estimate only. A high score does not mean the customer will certainly leave.")


main()
