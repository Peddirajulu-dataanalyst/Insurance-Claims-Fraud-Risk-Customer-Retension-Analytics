from Data_generation import generate_customers, generate_policies, generate_claims, generate_payments
from Data_Cleaning import clean_data
from Eda_Analysis import run_eda
from feature_engineering import run_feature_engineering
import logging

# Configure logging globally
logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    logging.info("Pipeline Started")

    generate_customers()
    logging.info("Customers generated")

    generate_policies()
    logging.info("Policies generated")

    generate_claims()
    logging.info("Claims generated")

    generate_payments()
    logging.info("Payments generated")

    clean_data()
    logging.info("Cleaning completed")

    run_eda()
    logging.info("EDA completed")

    run_feature_engineering()
    logging.info("Feature Engineering completed")

    logging.info("Pipeline Finished Successfully")
    print("Project completed successfully")

if __name__ == "__main__":
    main()
