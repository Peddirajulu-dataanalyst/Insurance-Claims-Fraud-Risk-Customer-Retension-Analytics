import pandas as pd
import numpy as np


def clean_data():

    print("="*50)
    print("STARTING DATA CLEANING")
    print("="*50)

    # -------------------------
    # Load datasets
    # -------------------------

    customers = pd.read_csv(
        "data/raw/customers.csv"
    )

    policies = pd.read_csv(
        "data/raw/policies.csv"
    )

    claims = pd.read_csv(
        "data/raw/claims.csv"
    )

    payments = pd.read_csv(
        "data/raw/payments.csv"
    )

    # -------------------------
    # Customers
    # -------------------------

    customers.drop_duplicates(inplace=True)

    customers["customer_name"] = (
        customers["customer_name"]
        .str.title()
    )

    customers["city"] = (
        customers["city"]
        .str.title()
    )

    customers["registration_date"] = pd.to_datetime(
        customers["registration_date"]
    )

    customers = customers[
        customers["income"] > 0
    ]

    customers = customers[
        (customers["age"] >= 18)
        &
        (customers["age"] <= 100)
    ]

    customers["occupation"] = (
        customers["occupation"]
        .fillna("Unknown")
    )

    # -------------------------
    # Policies
    # -------------------------

    policies.drop_duplicates(inplace=True)

    policies["start_date"] = pd.to_datetime(
        policies["start_date"]
    )

    policies["end_date"] = pd.to_datetime(
        policies["end_date"]
    )

    policies = policies[
        policies["premium_amount"] > 0
    ]

    policies = policies[
        policies["coverage_amount"] > 0
    ]

    # -------------------------
    # Claims
    # -------------------------

    claims.drop_duplicates(inplace=True)

    claims["claim_date"] = pd.to_datetime(
        claims["claim_date"]
    )

    claims = claims[
        claims["claim_amount"] >= 0
    ]

    claims = claims[
        claims["approved_amount"] >= 0
    ]

    claims = claims[
        claims["settlement_days"] >= 0
    ]

    claims["fraud_flag"] = (
        claims["fraud_flag"]
        .str.upper()
    )

    # -------------------------
    # Payments
    # -------------------------

    payments.drop_duplicates(inplace=True)

    payments["payment_date"] = pd.to_datetime(
        payments["payment_date"]
    )

    payments = payments[
        payments["premium_paid"] >= 0
    ]

    payments = payments[
        payments["late_days"] >= 0
    ]

    payments["payment_status"] = (
        payments["payment_status"]
        .str.title()
    )

    # -------------------------
    # Save
    # -------------------------

    customers.to_csv(
        "data/cleaned/clean_customers.csv",
        index=False
    )

    policies.to_csv(
        "data/cleaned/clean_policies.csv",
        index=False
    )

    claims.to_csv(
        "data/cleaned/clean_claims.csv",
        index=False
    )

    payments.to_csv(
        "data/cleaned/clean_payments.csv",
        index=False
    )

    print("Cleaning Completed")