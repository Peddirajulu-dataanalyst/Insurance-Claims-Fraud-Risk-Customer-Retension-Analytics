def generate_customers():
    
    print("Generating customers dataset...")
    
    import pandas as pd
    import numpy as np
    import random
    from faker import Faker

    fake = Faker()

    # -----------------------------
    # Configuration
    # -----------------------------

    NUM_CUSTOMERS = 300000

    cities = [
        "New York", "Chicago", "Dallas",
        "Los Angeles", "Houston",
        "Phoenix", "Seattle", "Miami",
        "Atlanta", "Boston"
    ]

    occupations = [
        "Engineer", "Doctor", "Teacher",
        "Business Owner", "Lawyer",
        "Accountant", "Manager",
        "Sales Executive", "Developer",
        "Consultant"
    ]

    policy_types = [
        "Health Insurance",
        "Auto Insurance",
        "Life Insurance",
        "Home Insurance"
    ]

    policy_statuses = [
        "Active",
        "Lapsed",
        "Cancelled"
    ]

    genders = ["Male", "Female"]

    marital_statuses = [
        "Single",
        "Married"
    ]

    # -----------------------------
    # Generate Data
    # -----------------------------

    customers = []

    for i in range(1, NUM_CUSTOMERS + 1):

        age = random.randint(21, 75)

        income = round(
            np.random.normal(70000, 25000)
        )

        # Prevent negative income
        if income < 20000:
            income = random.randint(20000, 40000)

        # Credit score logic
        credit_score = random.randint(300, 850)

        # High income customers tend to have better credit
        if income > 100000:
            credit_score = random.randint(650, 850)

        # Policy selection logic
        if income > 120000:
            policy_type = random.choice([
                "Life Insurance",
                "Health Insurance"
            ])
        else:
            policy_type = random.choice(policy_types)

        # Policy status logic
        if credit_score < 500:
            policy_status = random.choice([
                "Lapsed",
                "Cancelled"
            ])
        else:
            policy_status = random.choice(policy_statuses)

        customer = {
            "customer_id": i,
            "customer_name": fake.name(),
            "age": age,
            "gender": random.choice(genders),
            "city": random.choice(cities),
            "income": income,
            "occupation": random.choice(occupations),
            "policy_type": policy_type,
            "policy_status": policy_status,
            "credit_score": credit_score,
            "marital_status": random.choice(
                marital_statuses
            ),
            "registration_date": fake.date_between(
                start_date="-5y",
                end_date="today"
            )
        }

        customers.append(customer)

    # -----------------------------
    # Create DataFrame
    # -----------------------------

    customers_df = pd.DataFrame(customers)

    # -----------------------------
    # Save CSV
    # -----------------------------

    customers_df.to_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Raw\customers.csv",
        index=False
    )

    print("customers.csv created successfully")
    print(customers_df.head())

    print("customers.csv created")


def generate_policies():
    print("Generating policies dataset...")

    import pandas as pd
    import numpy as np
    import random
    from faker import Faker
    from datetime import timedelta

    fake = Faker()

    # -----------------------------------
    # Load customers dataset
    # -----------------------------------

    customers_df = pd.read_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Raw\customers.csv"
    )

    # -----------------------------------
    # Convert dataframe to records
    # MUCH FASTER
    # -----------------------------------

    customers_data = customers_df.to_dict(
        orient="records"
    )

    # -----------------------------------
    # Configuration
    # -----------------------------------

    NUM_POLICIES = 500000

    renewal_statuses = [
        "Renewed",
        "Not Renewed"
    ]

    policy_terms = [
        "1 Year",
        "2 Years",
        "5 Years"
    ]

    # -----------------------------------
    # Generate policies
    # -----------------------------------

    policies = []

    for i in range(1, NUM_POLICIES + 1):

        # FAST random selection
        customer = random.choice(
            customers_data
        )

        customer_id = customer["customer_id"]

        age = customer["age"]

        income = customer["income"]

        policy_status = customer[
            "policy_status"
        ]

        # -----------------------------------
        # Sync with customer table
        # -----------------------------------

        policy_category = customer[
            "policy_type"
        ]

        # -----------------------------------
        # Coverage logic
        # -----------------------------------

        if policy_category == "Life Insurance":

            coverage_amount = random.randint(
                200000,
                1000000
            )

        elif policy_category == "Health Insurance":

            coverage_amount = random.randint(
                50000,
                300000
            )

        elif policy_category == "Auto Insurance":

            coverage_amount = random.randint(
                10000,
                80000
            )

        else:

            coverage_amount = random.randint(
                80000,
                500000
            )

        # -----------------------------------
        # Premium logic
        # -----------------------------------

        premium_amount = round(
            coverage_amount * random.uniform(
                0.02,
                0.08
            ),
            2
        )

        if age > 60:

            premium_amount *= 1.20

        if income > 120000:

            premium_amount *= 1.15

        premium_amount = round(
            premium_amount,
            2
        )

        # -----------------------------------
        # Renewal logic
        # -----------------------------------

        if policy_status in [
            "Cancelled",
            "Lapsed"
        ]:

            renewal_status = "Not Renewed"

        else:

            renewal_status = random.choice(
                renewal_statuses
            )

        # -----------------------------------
        # Policy term logic
        # -----------------------------------

        policy_term = random.choice(
            policy_terms
        )

        if policy_term == "1 Year":

            term_days = 365

        elif policy_term == "2 Years":

            term_days = 365 * 2

        else:

            term_days = 365 * 5

        # -----------------------------------
        # Dates
        # -----------------------------------

        start_date = fake.date_between(
            start_date="-5y",
            end_date="today"
        )

        end_date = (
            pd.to_datetime(start_date)
            + timedelta(days=term_days)
        ).date()

        # -----------------------------------
        # Final record
        # -----------------------------------

        policy = {

            "policy_id": i,

            "customer_id": customer_id,

            "policy_category": policy_category,

            "premium_amount": premium_amount,

            "coverage_amount": coverage_amount,

            "policy_term": policy_term,

            "renewal_status": renewal_status,

            "agent_id": random.randint(
                1000,
                5000
            ),

            "start_date": start_date,

            "end_date": end_date
        }

        policies.append(policy)

    # -----------------------------------
    # Create dataframe
    # -----------------------------------

    policies_df = pd.DataFrame(
        policies
    )

    # -----------------------------------
    # Save CSV
    # -----------------------------------

    policies_df.to_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Raw\policies.csv",
        index=False
    )

    print(
        "policies.csv created successfully"
    )

    print(
        policies_df.head()
    )
    print("policies.csv created")


def generate_claims():

    print("Generating claims dataset...")

    import pandas as pd
    import numpy as np
    import random
    from faker import Faker

    fake = Faker()

    # -----------------------------------
    # Load datasets
    # -----------------------------------

    customers_df = pd.read_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Raw\customers.csv"
    )

    policies_df = pd.read_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Raw\policies.csv"
    )

    # -----------------------------------
    # Convert to fast-access structures
    # -----------------------------------

    customers_lookup = customers_df.set_index(
        "customer_id"
    ).to_dict(
        orient="index"
    )

    policies_data = policies_df.to_dict(
        orient="records"
    )

    # -----------------------------------
    # Configuration
    # -----------------------------------

    NUM_CLAIMS = 1200000

    claim_statuses = [
        "Approved",
        "Pending",
        "Denied"
    ]

    claim_types = [
        "Accident",
        "Hospitalization",
        "Vehicle Damage",
        "Surgery",
        "Property Damage"
    ]

    # -----------------------------------
    # Generate claims
    # -----------------------------------

    claims = []

    for i in range(1, NUM_CLAIMS + 1):

        # -----------------------------------
        # FAST random policy selection
        # -----------------------------------

        policy = random.choice(
            policies_data
        )

        customer_id = policy["customer_id"]

        policy_id = policy["policy_id"]

        coverage_amount = policy[
            "coverage_amount"
        ]  

        # -----------------------------------
        # FAST customer lookup
        # -----------------------------------

        customer = customers_lookup[
            customer_id
        ]

        credit_score = customer[
            "credit_score"
        ]

        age = customer["age"]

        # -----------------------------------
        # Claim amount logic
        # -----------------------------------

        claim_amount = round(
            random.uniform(
                0.05 * coverage_amount,
                0.60 * coverage_amount
            ),
            2
        )

        # -----------------------------------
        # Fraud logic
        # -----------------------------------

        fraud_probability = 0.02

        if credit_score < 500:

            fraud_probability += 0.10

        if claim_amount > (
            0.40 * coverage_amount
        ):

            fraud_probability += 0.08

        fraud_flag = np.random.choice(
            ["Yes", "No"],
            p=[
                fraud_probability,
                1 - fraud_probability
            ]
        )

        # -----------------------------------
        # Claim status logic
        # -----------------------------------

        if fraud_flag == "Yes":

            claim_status = np.random.choice(
                ["Denied", "Pending"],
                p=[0.70, 0.30]
            )

        else:

            claim_status = np.random.choice(
                claim_statuses,
                p=[0.75, 0.15, 0.10]
            )

        # -----------------------------------
        # Approved amount
        # -----------------------------------

        if claim_status == "Approved":

            approved_amount = round(
                claim_amount * random.uniform(
                    0.70,
                    1.00
                ),
                2
            )

        else:

            approved_amount = 0

        # -----------------------------------
        # Settlement logic
        # -----------------------------------

        if fraud_flag == "Yes":

            settlement_days = random.randint(
                30,
                120
            )

        else:

            settlement_days = random.randint(
                3,
                45
            )

        # -----------------------------------
        # Final claim record
        # -----------------------------------

        claim = {

            "claim_id": i,

            "customer_id": customer_id,

            "policy_id": policy_id,

            "claim_date": fake.date_between(
                start_date="-5y",
                end_date="today"
            ),

            "claim_amount": claim_amount,

            "approved_amount": approved_amount,

            "claim_status": claim_status,

            "fraud_flag": fraud_flag,

            "settlement_days": settlement_days,

            "claim_type": random.choice(
                claim_types
            )
        }

        claims.append(claim)

    # -----------------------------------
    # Create DataFrame
    # -----------------------------------

    claims_df = pd.DataFrame(
        claims
    )

    # -----------------------------------
    # Save CSV
    # -----------------------------------

    claims_df.to_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Raw\claims.csv",
        index=False
    )

    # -----------------------------------
    # Output
    # -----------------------------------

    print(
        "claims.csv created successfully"
    )

    print(
        claims_df.head()
    )

    print("claims.csv created")

def generate_payments():

    print("Generating payments dataset...")

    import pandas as pd
    import numpy as np
    import random
    from faker import Faker

    fake = Faker()

    # -----------------------------------
    # Load datasets
    # -----------------------------------

    customers_df = pd.read_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Raw\customers.csv"
    )

    policies_df = pd.read_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Raw\policies.csv"
    )

    # -----------------------------------
    # Convert to fast-access structures
    # -----------------------------------

    customers_lookup = customers_df.set_index(
        "customer_id"
    ).to_dict(
        orient="index"
    )

    policies_data = policies_df.to_dict(
        orient="records"
    )

    # -----------------------------------
    # Configuration
    # -----------------------------------

    NUM_PAYMENTS = 1500000

    payment_statuses = [
        "Paid",
        "Late",
        "Missed"
    ]

    payment_methods = [
        "Credit Card",
        "Debit Card",
        "UPI",
        "Bank Transfer"
    ]

    # -----------------------------------
    # Generate payments
    # -----------------------------------

    payments = []

    for i in range(1, NUM_PAYMENTS + 1):

        # -----------------------------------
        # FAST random policy selection
        # -----------------------------------

        policy = random.choice(
            policies_data
        )

        customer_id = policy[
            "customer_id"
        ]

        policy_id = policy[
            "policy_id"
        ]

        premium_amount = policy[
            "premium_amount"
        ]

        # -----------------------------------
        # FAST customer lookup
        # -----------------------------------

        customer = customers_lookup[
            customer_id
        ]

        credit_score = customer[
            "credit_score"
        ]

        # -----------------------------------
        # Payment status probability logic
        # -----------------------------------

        paid_prob = 0.70

        if credit_score < 500:

            late_prob = 0.25
            missed_prob = 0.05

        else:

            late_prob = 0.10
            missed_prob = 0.20

        payment_status = np.random.choice(
            payment_statuses,
            p=[
                paid_prob,
                late_prob,
                missed_prob
            ]
        )

        # -----------------------------------
        # Late payment logic
        # -----------------------------------

        if payment_status == "Late":

            late_days = random.randint(
                1,
                30
            )

        else:

            late_days = 0

        # -----------------------------------
        # Premium paid logic
        # -----------------------------------

        if payment_status == "Missed":

            premium_paid = 0

        else:

            premium_paid = round(
                premium_amount * random.uniform(
                    0.90,
                    1.10
                ),
                2
            )

        # -----------------------------------
        # Churn logic
        # -----------------------------------

        churn_flag = "No"

        if (
            payment_status == "Missed"
            and credit_score < 550
         ):

            churn_flag = "Yes"

        # -----------------------------------
        # Create payment record
        # -----------------------------------

        payment = {

            "payment_id": i,

            "customer_id": customer_id,

            "policy_id": policy_id,

            "payment_date": fake.date_between(
                start_date="-5y",
                end_date="today"
            ),

            "premium_paid": premium_paid,

            "payment_status": payment_status,

            "late_days": late_days,

            "payment_method": random.choice(
                payment_methods
            ),

            "churn_flag": churn_flag
        }

        payments.append(payment)

    # -----------------------------------
    # Create DataFrame
    # -----------------------------------

    payments_df = pd.DataFrame(
        payments
    )

    # -----------------------------------
    # Save CSV
    # -----------------------------------

    payments_df.to_csv(
        r"D:\python project files\Insurance Claims Fraud Risk & Customer Retension Analytics\data\Raw\payments.csv",
        index=False
    )

    # -----------------------------------
    # Output
    # -----------------------------------

    print(
        "payments.csv created successfully"
    )

    print(
        payments_df.head()
    )

    print("payments.csv created")

if __name__ == "__main__":
    generate_customers()
    generate_policies()
    generate_claims()
    generate_payments()
    print("All raw datasets generated successfully.")