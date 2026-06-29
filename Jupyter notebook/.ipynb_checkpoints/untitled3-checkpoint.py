import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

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


def age_distribution():
    sns.histplot(customers["age"], bins=20)
    plt.title("Customer Age Distribution")
    plt.show()

def gender_distribution():
    sns.countplot(data=customers, x="gender")
    plt.title("Gender Distribution")
    plt.show()

def policy_distribution():
    sns.countplot(data=policies, x="policy_category")
    plt.xticks(rotation=45)
    plt.title("Policy Category Distribution")
    plt.show()

def premium_revenue():
    policy_rev = policies.groupby(
        "policy_category"
    )["premium_amount"].sum()

    policy_rev.plot(kind="bar")
    plt.title("Premium Revenue by Policy Category")
    plt.show()

def claim_status_distribution():
    sns.countplot(
        data=claims,
        x='claim_status'
    )

    plt.show()

def Fraud_Non_Fraud():
    sns.countplot(
        data=claims,
        x='fraud_flag'
    )

    plt.show()

def Settlement_days_distribution():
    sns.histplot(
        claims['settlement_days'],
        bins=30
    )

    plt.show()

def payment_status():
    sns.countplot(
        data=payments,
        x='payment_status'
    )

    plt.show()

def payment_method():
    sns.countplot(
        data=payments,
        x='payment_method'
    )

    plt.xticks(rotation=45)
    plt.show()

def churn_distribution():
    sns.countplot(
        data=payments,
        x='churn_flag'  
    )

    plt.show()

def Fraud_by_claim_type():
    fraud_claims = claims[
        claims['fraud_flag'] == 'YES'
    ]

    sns.countplot(
        data=fraud_claims,
        x='claim_type'
    )

    plt.xticks(rotation=45)
    plt.show()

def correlation_analysis():
    numeric_cols = [
        'claim_amount',
        'approved_amount',
        'settlement_days'
    ]  

    corr = claims[numeric_cols].corr()

    sns.heatmap(
        corr,
        annot=True
    )

    plt.show()

def loss_ratio():
    total_claims_paid = claims[
        'approved_amount'
    ].sum()

    total_premium = policies[
        'premium_amount'
    ].sum()

    loss_ratio = (
        total_claims_paid /
        total_premium
    )

    print(loss_ratio)

# -------------------------
# Wrapper
# -------------------------

def run_eda():
    print("Running EDA...")

    age_distribution()
    gender_distribution()
    policy_distribution()
    premium_revenue()
    claim_status_distribution()
    Fraud_Non_Fraud()
    Settlement_days_distribution()
    payment_status()
    payment_method()
    churn_distribution()
    Fraud_by_claim_type()
    correlation_analysis()
    loss_ratio()

    print("EDA completed successfully.")

# Runner pipeline
if __name__ == "__main__":
    run_eda()