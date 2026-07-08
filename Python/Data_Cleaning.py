import pandas as pd
import numpy as np
import os

def clean_data():

    print("=" * 50)
    print("STARTING DATA CLEANING")
    print("=" * 50)

    # -----------------------------------
    # Create output folder if not exists
    # -----------------------------------

    os.makedirs(
        r"data\cleaned",
        exist_ok=True
    )

    # -----------------------------------
    # Load datasets
    # -----------------------------------

    customers = pd.read_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Raw\customers.csv"
    )

    policies = pd.read_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Raw\policies.csv"
    )

    claims = pd.read_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Raw\claims.csv"
    )

    payments = pd.read_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Raw\payments.csv"
    )

    print("\nRaw Dataset Shapes")
    print("Customers :", customers.shape)
    print("Policies  :", policies.shape)
    print("Claims    :", claims.shape)
    print("Payments  :", payments.shape)

    # ===================================
    # Customers Cleaning
    # ===================================

    customers.drop_duplicates(
        subset=["customer_id"],
        inplace=True
    )

    customers = customers[
        customers["customer_id"].notna()
    ]

    customers["customer_name"] = (
        customers["customer_name"]
        .str.title()
    )

    customers["city"] = (
        customers["city"]
        .str.title()
    )

    customers["registration_date"] = pd.to_datetime(
        customers["registration_date"],
        errors="coerce"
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

    # ===================================
    # Policies Cleaning
    # ===================================

    policies.drop_duplicates(
        subset=["policy_id"],
        inplace=True
    )

    policies = policies[
        policies["policy_id"].notna()
    ]

    policies["start_date"] = pd.to_datetime(
        policies["start_date"],
        errors="coerce"
    )

    policies["end_date"] = pd.to_datetime(
        policies["end_date"],
        errors="coerce"
    )

    policies = policies[
        policies["premium_amount"] > 0
    ]

    policies = policies[
        policies["coverage_amount"] > 0
    ]

    policies = policies[
        policies["end_date"]
        >
        policies["start_date"]
    ]

    # ===================================
    # Claims Cleaning
    # ===================================

    claims.drop_duplicates(
        subset=["claim_id"],
        inplace=True
    )

    claims = claims[
        claims["claim_id"].notna()
    ]

    claims["claim_date"] = pd.to_datetime(
        claims["claim_date"],
        errors="coerce"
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

    # Approved amount should not exceed claim amount

    claims = claims[
        claims["approved_amount"]
        <=
        claims["claim_amount"]
    ]

    claims["fraud_flag"] = (
        claims["fraud_flag"]
        .astype(str)
        .str.upper()
        .str.strip()
    )

    # ===================================
    # Payments Cleaning
    # ===================================

    payments.drop_duplicates(
        subset=["payment_id"],
        inplace=True
    )

    payments = payments[
        payments["payment_id"].notna()
    ]

    payments["payment_date"] = pd.to_datetime(
        payments["payment_date"],
        errors="coerce"
    )

    payments = payments[
        payments["premium_paid"] >= 0
    ]

    payments = payments[
        payments["late_days"] >= 0
    ]

    payments["payment_status"] = (
        payments["payment_status"]
        .astype(str)
        .str.title()
        .str.strip()
    )

    # ===================================
    # Save Cleaned Files
    # ===================================

    customers.to_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Cleaned\clean_customers.csv",
        index=False
    )

    policies.to_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Cleaned\clean_policies.csv",
        index=False
    )

    claims.to_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Cleaned\clean_claims.csv",
        index=False
    )

    payments.to_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Cleaned\clean_payments.csv",
        index=False
    )

    # ===================================
    # Logging
    # ===================================

    print("\nCleaned Dataset Shapes")
    print("Customers :", customers.shape)
    print("Policies  :", policies.shape)
    print("Claims    :", claims.shape)
    print("Payments  :", payments.shape)

    print("\nCleaning Completed Successfully")


# ===================================
# Runner
# ===================================

if __name__ == "__main__":
    clean_data()