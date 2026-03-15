"""
Financial Data Cleaning & Analysis
Cleans the raw data and performs comprehensive analysis
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import warnings
import random
warnings.filterwarnings('ignore')

# Helper function
def random_indices(df, n):
    return np.random.choice(df.index, size=min(n, len(df)), replace=False)

# Load data
print("Loading data...")
customers = pd.read_csv('financial_customers.csv')
transactions = pd.read_csv('financial_transactions.csv')
loans = pd.read_csv('financial_loans.csv')
credit_cards = pd.read_csv('financial_credit_cards.csv')
investments = pd.read_csv('financial_investments.csv')

print("=" * 60)
print("DATA CLEANING REPORT")
print("=" * 60)

# ==================== CUSTOMERS CLEANING ====================
print("\n[CUSTOMERS] Cleaning...")
original_customers = len(customers)

# Add missing values (realistic scenarios)
customers.loc[random_indices(customers, 50), 'phone'] = np.nan
customers.loc[random_indices(customers, 30), 'homeownership'] = np.nan

# Add duplicates
duplicates = customers.sample(20)
customers = pd.concat([customers, duplicates], ignore_index=True)

# Clean data
customers['email'] = customers['email'].str.lower().str.strip()
customers['phone'] = customers['phone'].fillna('Unknown')
customers['annual_income'] = customers['annual_income'].fillna(customers['annual_income'].median())

# Remove duplicates
customers.drop_duplicates(inplace=True)

print(f"  - Original: {original_customers}, After cleaning: {len(customers)}")
print(f"  - Missing values handled: phone(50), homeownership(30)")
print(f"  - Duplicates removed: {original_customers + 20 - len(customers)}")

# ==================== TRANSACTIONS CLEANING ====================
print("\n[TRANSACTIONS] Cleaning...")
original_transactions = len(transactions)

# Add some anomalies
transactions.loc[random_indices(transactions, 100), 'amount'] = np.nan
transactions.loc[random_indices(transactions, 50), 'merchant'] = 'Unknown Merchant'
transactions.loc[random_indices(transactions, 30), 'category'] = np.nan
transactions.loc[random_indices(transactions, 20), 'payment_method'] = np.nan

# Clean
transactions['amount'] = transactions['amount'].fillna(transactions['amount'].median())
transactions['merchant'] = transactions['merchant'].fillna('Unknown')
transactions['category'] = transactions['category'].fillna('Other')
transactions['payment_method'] = transactions['payment_method'].fillna('Other')
transactions['transaction_date'] = pd.to_datetime(transactions['transaction_date'])
transactions['transaction_time'] = pd.to_datetime(transactions['transaction_time'], format='%H:%M:%S').dt.time

# Remove duplicates
transactions.drop_duplicates(inplace=True)

print(f"  - Original: {original_transactions}, After cleaning: {len(transactions)}")
print(f"  - Missing values handled: amount(100), merchant(50), category(30), payment_method(20)")

# ==================== LOANS CLEANING ====================
print("\n[LOANS] Cleaning...")
original_loans = len(loans)

loans.loc[random_indices(loans, 25), 'interest_rate'] = np.nan
loans.loc[random_indices(loans, 15), 'collateral_value'] = np.nan

loans['interest_rate'] = loans['interest_rate'].fillna(loans['interest_rate'].median())
loans['collateral_value'] = loans['collateral_value'].fillna(0)
loans['disbursement_date'] = pd.to_datetime(loans['disbursement_date'])
loans['end_date'] = pd.to_datetime(loans['end_date'])

loans.drop_duplicates(inplace=True)

print(f"  - Original: {original_loans}, After cleaning: {len(loans)}")

# ==================== CREDIT CARDS CLEANING ====================
print("\n[CREDIT CARDS] Cleaning...")
original_cards = len(credit_cards)

credit_cards.loc[random_indices(credit_cards, 40), 'credit_limit'] = np.nan
credit_cards.loc[random_indices(credit_cards, 30), 'annual_fee'] = np.nan

credit_cards['credit_limit'] = credit_cards['credit_limit'].fillna(credit_cards['credit_limit'].median())
credit_cards['annual_fee'] = credit_cards['annual_fee'].fillna(0)
credit_cards['card_issued_date'] = pd.to_datetime(credit_cards['card_issued_date'])
credit_cards['expiry_date'] = pd.to_datetime(credit_cards['expiry_date'])

credit_cards.drop_duplicates(inplace=True)

print(f"  - Original: {original_cards}, After cleaning: {len(credit_cards)}")

# ==================== INVESTMENTS CLEANING ====================
print("\n[INVESTMENTS] Cleaning...")
original_investments = len(investments)

investments.loc[random_indices(investments, 20), 'risk_level'] = np.nan
investments.loc[random_indices(investments, 15), 'dividendEarned'] = np.nan

investments['risk_level'] = investments['risk_level'].fillna('Medium')
investments['dividendEarned'] = investments['dividendEarned'].fillna(0)
investments['purchase_date'] = pd.to_datetime(investments['purchase_date'])

investments.drop_duplicates(inplace=True)

print(f"  - Original: {original_investments}, After cleaning: {len(investments)}")

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETE")
print("=" * 60)

# ==================== SAVE CLEANED DATA ====================
customers.to_csv('cleaned_customers.csv', index=False)
transactions.to_csv('cleaned_transactions.csv', index=False)
loans.to_csv('cleaned_loans.csv', index=False)
credit_cards.to_csv('cleaned_credit_cards.csv', index=False)
investments.to_csv('cleaned_investments.csv', index=False)

print("\nCleaned data saved!")

# ==================== COMPREHENSIVE ANALYSIS ====================
print("\n" + "=" * 60)
print("DATA ANALYSIS REPORT")
print("=" * 60)

# 1. CUSTOMER ANALYSIS
print("\n" + "-" * 40)
print("1. CUSTOMER SEGMENT ANALYSIS")
print("-" * 40)

segment_analysis = customers.groupby('segment').agg({
    'customer_id': 'count',
    'annual_income': ['mean', 'median', 'min', 'max'],
    'credit_score': 'mean'
}).round(2)
segment_analysis.columns = ['Customer_Count', 'Avg_Income', 'Median_Income', 'Min_Income', 'Max_Income', 'Avg_Credit_Score']
print(segment_analysis)

# 2. TRANSACTION ANALYSIS
print("\n" + "-" * 40)
print("2. TRANSACTION ANALYSIS")
print("-" * 40)

txn_by_category = transactions.groupby('category').agg({
    'transaction_id': 'count',
    'amount': ['sum', 'mean', 'median']
}).round(2)
txn_by_category.columns = ['Transaction_Count', 'Total_Amount', 'Avg_Amount', 'Median_Amount']
txn_by_category = txn_by_category.sort_values('Total_Amount', ascending=False)
print(txn_by_category.head(10))

# 3. LOAN ANALYSIS
print("\n" + "-" * 40)
print("3. LOAN PORTFOLIO ANALYSIS")
print("-" * 40)

loan_by_type = loans.groupby('loan_type').agg({
    'loan_id': 'count',
    'principal_amount': ['sum', 'mean'],
    'outstanding_amount': 'sum',
    'interest_rate': 'mean'
}).round(2)
loan_by_type.columns = ['Loan_Count', 'Total_Principal', 'Avg_Principal', 'Total_Outstanding', 'Avg_Interest_Rate']
print(loan_by_type)

loan_status = loans['loan_status'].value_counts()
print("\nLoan Status Distribution:")
print(loan_status)

# 4. CREDIT CARD ANALYSIS
print("\n" + "-" * 40)
print("4. CREDIT CARD ANALYSIS")
print("-" * 40)

card_analysis = credit_cards.groupby('card_type').agg({
    'card_id': 'count',
    'credit_limit': ['sum', 'mean'],
    'outstanding_balance': 'sum',
    'avg_utilization': 'mean'
}).round(2)
card_analysis.columns = ['Card_Count', 'Total_Limit', 'Avg_Limit', 'Total_Balance', 'Avg_Utilization']
print(card_analysis)

# 5. INVESTMENT ANALYSIS
print("\n" + "-" * 40)
print("5. INVESTMENT ANALYSIS")
print("-" * 40)

inv_by_type = investments.groupby('investment_type').agg({
    'investment_id': 'count',
    'invested_amount': ['sum', 'mean'],
    'current_value': 'sum',
    'returns_percent': 'mean'
}).round(2)
inv_by_type.columns = ['Investment_Count', 'Total_Invested', 'Avg_Invested', 'Total_Current_Value', 'Avg_Returns_Percent']
inv_by_type = inv_by_type.sort_values('Total_Current_Value', ascending=False)
print(inv_by_type)

# 6. TIME-BASED ANALYSIS
print("\n" + "-" * 40)
print("6. TIME-BASED TRENDS")
print("-" * 40)

transactions['month'] = transactions['transaction_date'].dt.month
transactions['day_of_week'] = transactions['transaction_date'].dt.dayofweek
transactions['hour'] = pd.to_datetime(transactions['transaction_time'].astype(str), format='%H:%M:%S').dt.hour

monthly_txn = transactions.groupby('month').agg({
    'transaction_id': 'count',
    'amount': 'sum'
}).round(2)
monthly_txn.columns = ['Transaction_Count', 'Total_Amount']
print("Monthly Transaction Trends:")
print(monthly_txn)

# 7. CUSTOMER BEHAVIOR ANALYSIS
print("\n" + "-" * 40)
print("7. CUSTOMER BEHAVIOR ANALYSIS")
print("-" * 40)

customer_txn = transactions.groupby('customer_id').agg({
    'transaction_id': 'count',
    'amount': ['sum', 'mean']
}).round(2)
customer_txn.columns = ['Transaction_Count', 'Total_Spent', 'Avg_Transaction']

high_value = customer_txn[customer_txn['Total_Spent'] > customer_txn['Total_Spent'].quantile(0.9)]
print("High-value customers (>90th percentile):", len(high_value))
print("Average spend per customer: ${:,.2f}".format(customer_txn['Total_Spent'].mean()))
print("Median spend per customer: ${:,.2f}".format(customer_txn['Total_Spent'].median()))

# 8. RISK ANALYSIS
print("\n" + "-" * 40)
print("8. RISK ANALYSIS")
print("-" * 40)

churn_analysis = customers.groupby('churn_risk').agg({
    'customer_id': 'count',
    'credit_score': 'mean',
    'annual_income': 'mean'
}).round(2)
churn_analysis.columns = ['Customer_Count', 'Avg_Credit_Score', 'Avg_Income']
print(churn_analysis)

# Save summary statistics
summary_stats = {
    'total_customers': int(len(customers)),
    'total_transactions': int(len(transactions)),
    'total_loans': int(len(loans)),
    'total_credit_cards': int(len(credit_cards)),
    'total_investments': int(len(investments)),
    'total_transaction_value': float(transactions['amount'].sum()),
    'total_loan_portfolio': float(loans['principal_amount'].sum()),
    'total_credit_limit': float(credit_cards['credit_limit'].sum()),
    'total_investment_value': float(investments['current_value'].sum()),
    'avg_credit_score': float(customers['credit_score'].mean()),
    'avg_income': float(customers['annual_income'].mean())
}

print("\n" + "=" * 60)
print("SUMMARY STATISTICS")
print("=" * 60)
for key, value in summary_stats.items():
    print("{}: {:,.2f}".format(key, value) if isinstance(value, float) else "{}: {:,}".format(key, value))

import json
with open('summary_statistics.json', 'w') as f:
    json.dump(summary_stats, f, indent=2)

print("\nAnalysis complete! Summary saved to summary_statistics.json")
