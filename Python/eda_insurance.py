import pandas as pd

print("Loading datasets...")

customers = pd.read_csv("data/cleaned/clean_customers.csv")
policies = pd.read_csv("data/cleaned/clean_policies.csv")
claims = pd.read_csv("data/cleaned/clean_claims.csv")
payments = pd.read_csv("data/cleaned/clean_payments.csv")

# =====================================================
# CUSTOMER ANALYSIS
# =====================================================

print("\nCUSTOMER ANALYSIS")

print("Total Customers:",
      customers["customer_id"].nunique())

print("Average Age:",
      round(customers["age"].mean(),2))

print("Average Income:",
      round(customers["income"].mean(),2))

print("\nGender Distribution")
print(customers["gender"].value_counts())

print("\nTop Cities")
print(customers["city"].value_counts().head(10))

# =====================================================
# POLICY ANALYSIS
# =====================================================

print("\nPOLICY ANALYSIS")

total_policies = policies["policy_id"].nunique()

total_premium = policies["premium_amount"].sum()

avg_premium = policies["premium_amount"].mean()

renewal_rate = (
    policies["renewal_status"]
    .eq("Renewed")
    .mean() * 100
)

print("Total Policies:", total_policies)

print("Total Premium Revenue:",
      round(total_premium,2))

print("Average Premium:",
      round(avg_premium,2))

print("Renewal Rate:",
      round(renewal_rate,2), "%")

print("\nPremium by Policy Category")

print(
    policies.groupby(
        "policy_category"
    )["premium_amount"]
    .sum()
    .sort_values(ascending=False)
)

# =====================================================
# CLAIM ANALYSIS
# =====================================================

print("\nCLAIMS ANALYSIS")

total_claims = claims["claim_id"].nunique()

approved_claims = (
    claims["claim_status"]=="Approved"
).sum()

denied_claims = (
    claims["claim_status"]=="Denied"
).sum()

fraud_claims = (
    claims["fraud_flag"]=="YES"
).sum()

avg_settlement = (
    claims["settlement_days"]
    .mean()
)

print("Total Claims:", total_claims)

print("Approved Claims:",
      approved_claims)

print("Denied Claims:",
      denied_claims)

print("Fraud Claims:",
      fraud_claims)

print("Average Settlement Days:",
      round(avg_settlement,2))

# =====================================================
# LOSS RATIO
# =====================================================

print("\nLOSS RATIO ANALYSIS")

total_claim_paid = claims[
    "approved_amount"
].sum()

loss_ratio = (
    total_claim_paid /
    total_premium
)

print("Total Premium Revenue:",
      round(total_premium,2))

print("Total Approved Claims:",
      round(total_claim_paid,2))

print("Loss Ratio:",
      round(loss_ratio,4))

# =====================================================
# PAYMENT ANALYSIS
# =====================================================

print("\nPAYMENT ANALYSIS")

total_payments = (
    payments["payment_id"]
    .nunique()
)

late_payments = (
    payments["payment_status"]
    == "Late"
).sum()

missed_payments = (
    payments["payment_status"]
    == "Missed"
).sum()

collection_rate = (
    (payments["premium_paid"] > 0)
    .mean() * 100
)

print("Total Payments:",
      total_payments)

print("Late Payments:",
      late_payments)

print("Missed Payments:",
      missed_payments)

print("Collection Rate:",
      round(collection_rate,2), "%")

# =====================================================
# CHURN ANALYSIS
# =====================================================

print("\nCHURN ANALYSIS")

churn_customers = (
    payments["churn_flag"]
    == "Yes"
).sum()

print("Potential Churn Customers:",
      churn_customers)

# =====================================================
# FRAUD ANALYSIS
# =====================================================

print("\nFRAUD ANALYSIS")

fraud_by_claim_type = (
    claims[
        claims["fraud_flag"]=="YES"
    ]
    .groupby("claim_type")
    ["claim_id"]
    .count()
)

print(fraud_by_claim_type)

# =====================================================
# PARETO ANALYSIS
# =====================================================

print("\nPARETO ANALYSIS")

customer_revenue = (
    policies.groupby("customer_id")
    ["premium_amount"]
    .sum()
    .reset_index()
)

customer_revenue = (
    customer_revenue
    .sort_values(
        "premium_amount",
        ascending=False
    )
)

top_20_count = int(
    len(customer_revenue) * 0.20
)

top_20_revenue = (
    customer_revenue
    .head(top_20_count)
    ["premium_amount"]
    .sum()
)

total_revenue = (
    customer_revenue
    ["premium_amount"]
    .sum()
)

pareto_pct = (
    top_20_revenue /
    total_revenue
) * 100

print(
    "Top 20% Customers Revenue Contribution:",
    round(pareto_pct,2),
    "%"
)

print("\nEDA COMPLETED")