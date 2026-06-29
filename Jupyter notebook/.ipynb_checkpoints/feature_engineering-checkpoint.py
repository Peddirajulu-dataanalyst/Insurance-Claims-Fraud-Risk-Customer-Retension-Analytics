import pandas as pd
import numpy as np

# -----------------------------------
# Load datasets
# -----------------------------------

customers = pd.read_csv(
    r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Cleaned\clean_customers.csv"
)

policies = pd.read_csv(
    r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Cleaned\clean_policies.csv"
)

claims = pd.read_csv(
    r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Cleaned\clean_claims.csv"
)

payments = pd.read_csv(
    r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Cleaned\clean_payments.csv"
)

# -----------------------------------
# Aggregation Functions
# -----------------------------------

def total_premium_paid():
    return (
        payments.groupby("customer_id")
        .agg(
            total_premium_paid=("premium_paid", "sum")
        )
        .reset_index()
    )


def total_claims():
    return (
        claims.groupby("customer_id")
        .agg(
            total_claims=("claim_id", "count")
        )
        .reset_index()
    )


def total_claim_amount():
    return (
        claims.groupby("customer_id")
        .agg(
            total_claim_amount=("claim_amount", "sum")
        )
        .reset_index()
    )


def approved_claim_amount():
    return (
        claims.groupby("customer_id")
        .agg(
            approved_claim_amount=("approved_amount", "sum")
        )
        .reset_index()
    )


def claim_frequency():
    return (
        claims.groupby("customer_id")
        .agg(
            claim_frequency=("claim_id", "count")
        )
        .reset_index()
    )


def fraud_count():
    return (
        claims[
            claims["fraud_flag"] == "Yes"   # Check your actual values
        ]
        .groupby("customer_id")
        .agg(
            fraud_count=("claim_id", "count")
        )
        .reset_index()
    )


def late_payment_count():
    return (
        payments[
            payments["payment_status"] == "Late"
        ]
        .groupby("customer_id")
        .agg(
            late_payment_count=("payment_id", "count")
        )
        .reset_index()
    )


def missed_payment_count():
    return (
        payments[
            payments["payment_status"] == "Missed"
        ]
        .groupby("customer_id")
        .agg(
            missed_payment_count=("payment_id", "count")
        )
        .reset_index()
    )

# -----------------------------------
# Build Customer Features
# -----------------------------------

def build_customer_features():

    premium_features_df = total_premium_paid()
    claim_count_df = total_claims()
    claim_amount_df = total_claim_amount()
    approved_amount_df = approved_claim_amount()
    claim_frequency_df = claim_frequency()
    fraud_count_df = fraud_count()
    late_payment_df = late_payment_count()
    missed_payment_df = missed_payment_count()

    customer_features = customers.copy()

    customer_features = (
        customer_features
        .merge(premium_features_df, on="customer_id", how="left")
        .merge(claim_count_df, on="customer_id", how="left")
        .merge(claim_amount_df, on="customer_id", how="left")
        .merge(approved_amount_df, on="customer_id", how="left")
        .merge(claim_frequency_df, on="customer_id", how="left")
        .merge(fraud_count_df, on="customer_id", how="left")
        .merge(late_payment_df, on="customer_id", how="left")
        .merge(missed_payment_df, on="customer_id", how="left")
    )

    customer_features.fillna(0, inplace=True)

    return customer_features

# -----------------------------------
# Risk Segment
# -----------------------------------

def risk_segment(score):

    if score <= 10:
        return "Low Risk"

    elif score <= 20:
        return "Medium Risk"

    elif score <= 35:
        return "High Risk"

    else:
        return "Fraud Risk"

# -----------------------------------
# Premium Segment
# -----------------------------------

def premium_segment(x):

    if x >= 100000:
        return "VIP"

    elif x >= 50000:
        return "High Value"

    elif x >= 20000:
        return "Medium Value"

    else:
        return "Low Value"

# -----------------------------------
# Churn Risk
# -----------------------------------

def churn_risk(row):

    score = (
        row["late_payment_count"]
        + row["missed_payment_count"]
    )

    if score <= 2:
        return "Low"

    elif score <= 5:
        return "Medium"

    else:
        return "High"

# -----------------------------------
# Execute Pipeline
# -----------------------------------

def run_feature_engineering():

    customer_features = build_customer_features()

    customer_features["risk_score"] = (
          customer_features["claim_frequency"] * 2
        + customer_features["fraud_count"] * 5
        + customer_features["late_payment_count"] * 2
        + customer_features["missed_payment_count"] * 3
    )

    customer_features["risk_segment"] = (
        customer_features["risk_score"]
        .apply(risk_segment)
    )

    customer_features["premium_segment"] = (
        customer_features["total_premium_paid"]
        .apply(premium_segment)
    )

    customer_features["churn_risk"] = (
        customer_features.apply(
            churn_risk,
            axis=1
        )
    )

    customer_features.to_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Processed\customer_features.csv",
        index=False
    )

    print("customer_features.csv created successfully")

    return customer_features

if __name__ == "__main__":
    customer_features = run_feature_engineering()
    print(customer_features.head())