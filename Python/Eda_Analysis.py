import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import os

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

os.makedirs(
    r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda",
    exist_ok=True
)

def age_distribution():
    
    plt.figure(figsize=(8,5))
    
    sns.histplot(customers["age"], bins=20)
    plt.title("Customer Age Distribution")
    plt.savefig(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\age_distribution.png"
    )
    plt.close()

def gender_distribution():
    
    plt.figure(figsize=(8,5))
    
    sns.countplot(data=customers, x="gender")
    plt.title("Gender Distribution")
    plt.savefig(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\gender_distribution.png"
    )
    plt.close()

def policy_distribution():
    
    plt.figure(figsize=(8,5))
    
    sns.countplot(data=policies, x="policy_category")
    plt.xticks(rotation=45)
    plt.title("Policy Category Distribution")
    plt.savefig(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\policy_distribution.png"
    )
    plt.close()

def premium_revenue():
    
    plt.figure(figsize=(8,5))
    
    policy_rev = policies.groupby(
        "policy_category"
    )["premium_amount"].sum()

    policy_rev.plot(kind="bar")
    plt.title("Premium Revenue by Policy Category")
    plt.savefig(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\premium_revenue.png"
    )
    plt.close()

def claim_status_distribution():
    
    plt.figure(figsize=(8,5))
    
    sns.countplot(
        data=claims,
        x='claim_status'
    )

    plt.savefig(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\claim_status_distribution.png"
    )
    plt.close()

def fraud_non_fraud():
    
    plt.figure(figsize=(8,5))
    
    sns.countplot(
        data=claims,
        x='fraud_flag'
    )

    plt.savefig(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\fraud_non_fraud.png"
    )
    plt.close()

def settlement_days_distribution():
    
    plt.figure(figsize=(8,5))
    
    sns.histplot(
        claims['settlement_days'],
        bins=30
    )

    plt.savefig(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\settlement_days_distribution.png"
    )
    plt.close()

def payment_status():
    
    plt.figure(figsize=(8,5))
    
    sns.countplot(
        data=payments,
        x='payment_status'
    )

    plt.savefig(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\payment_status.png"
    )
    plt.close()

def payment_method():
    
    plt.figure(figsize=(8,5))
    
    sns.countplot(
        data=payments,
        x='payment_method'
    )

    plt.xticks(rotation=45)
    plt.savefig(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\payment_method.png"
    )
    plt.close()

def churn_distribution():
    
    plt.figure(figsize=(8,5))
    
    sns.countplot(
        data=payments,
        x='churn_flag'  
    )

    plt.savefig(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\churn_distribution.png"
    )
    plt.close()

def fraud_by_claim_type():
    
    plt.figure(figsize=(8,5))
    
    fraud_claims = claims[
        claims['fraud_flag'] == 'YES'
    ]

    sns.countplot(
        data=fraud_claims,
        x='claim_type'
    )

    plt.xticks(rotation=45)
    plt.savefig(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\fraud_by_claim_type.png"
    )
    plt.close()

def correlation_analysis():
    
    plt.figure(figsize=(8,5))
    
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

    plt.savefig(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\correlation_analysis.png"
    )
    plt.close()

def loss_ratio():

    total_claims_paid = claims[
        "approved_amount"
    ].sum()

    total_premium = policies[
        "premium_amount"
    ].sum()

    loss_ratio_value = (
        total_claims_paid /
        total_premium
    )

    pd.DataFrame({
        "metric":["Loss Ratio"],
        "value":[loss_ratio_value]
    }).to_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\loss_ratio.csv",
        index=False
    )

    print(f"Loss Ratio: {loss_ratio_value:.2f}")


def create_summary_report():

    total_customers = customers["customer_id"].nunique()

    total_policies = policies["policy_id"].nunique()

    total_claims = claims["claim_id"].nunique()

    total_payments = payments["payment_id"].nunique()

    total_premium = policies["premium_amount"].sum()

    total_claim_amount = claims["claim_amount"].sum()

    total_approved_amount = claims["approved_amount"].sum()

    loss_ratio = (
        total_approved_amount /
        total_premium
    )

    fraud_rate = (
        (claims["fraud_flag"] == "YES").mean()
        * 100
    )

    churn_rate = (
        (payments["churn_flag"] == "Yes").mean()
        * 100
    )

    avg_premium = (
        policies["premium_amount"].mean()
    )

    avg_claim_amount = (
        claims["claim_amount"].mean()
    )

    summary_df = pd.DataFrame({

        "Metric": [
            "Total Customers",
            "Total Policies",
            "Total Claims",
            "Total Payments",
            "Total Premium Revenue",
            "Total Claim Amount",
            "Total Approved Amount",
            "Loss Ratio",
            "Fraud Rate (%)",
            "Churn Rate (%)",
            "Average Premium",
            "Average Claim Amount"
        ],

        "Value": [
            total_customers,
            total_policies,
            total_claims,
            total_payments,
            total_premium,
            total_claim_amount,
            total_approved_amount,
            round(loss_ratio, 2),
            round(fraud_rate, 2),
            round(churn_rate, 2),
            round(avg_premium, 2),
            round(avg_claim_amount, 2)
        ]
    })

    summary_df.to_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\eda\eda_summary_report.csv",
        index=False
    )

    print(summary_df)
    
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
    fraud_non_fraud()
    settlement_days_distribution()
    payment_status()
    payment_method()
    churn_distribution()
    fraud_by_claim_type()
    correlation_analysis()
    loss_ratio()
    create_summary_report()

    print("EDA completed successfully.")

# Runner pipeline
if __name__ == "__main__":
    run_eda()