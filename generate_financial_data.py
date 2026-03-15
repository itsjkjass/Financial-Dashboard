"""
Financial Dataset Generator
Creates a comprehensive multi-table financial dataset
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import json

np.random.seed(42)
random.seed(42)

# Constants
N_CUSTOMERS = 5000
N_TRANSACTIONS = 75000
N_LOANS = 3500
N_CREDIT_CARDS = 6200
N_INVESTMENTS = 4800

# Customer Segments
SEGMENTS = {
    'Premium': {'count': 500, 'income_range': (150000, 500000)},
    'Mass Affluent': {'count': 1500, 'income_range': (75000, 150000)},
    'Mass Market': {'count': 2500, 'income_range': (30000, 75000)},
    'Sub-prime': {'count': 500, 'income_range': (20000, 30000)}
}

def generate_customers():
    """Generate customer data"""
    first_names = ['James', 'Mary', 'John', 'Patricia', 'Robert', 'Jennifer', 'Michael', 'Linda', 
                  'William', 'Barbara', 'David', 'Elizabeth', 'Richard', 'Susan', 'Joseph', 'Jessica',
                  'Thomas', 'Sarah', 'Christopher', 'Karen', 'Daniel', 'Nancy', 'Matthew', 'Lisa',
                  'Anthony', 'Betty', 'Mark', 'Margaret', 'Donald', 'Sandra']
    
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis',
                 'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson',
                 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin', 'Lee', 'Perez', 'Thompson',
                 'White', 'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis', 'Robinson']
    
    cities = {
        'New York': {'state': 'NY', 'zip_range': (10001, 10499)},
        'Los Angeles': {'state': 'CA', 'zip_range': (90001, 90999)},
        'Chicago': {'state': 'IL', 'zip_range': (60601, 60799)},
        'Houston': {'state': 'TX', 'zip_range': (77001, 77599)},
        'Phoenix': {'state': 'AZ', 'zip_range': (85001, 85399)},
        'Philadelphia': {'state': 'PA', 'zip_range': (19093, 19299)},
        'San Antonio': {'state': 'TX', 'zip_range': (78201, 78399)},
        'San Diego': {'state': 'CA', 'zip_range': (92101, 92299)},
        'Dallas': {'state': 'TX', 'zip_range': (75201, 75499)},
        'San Jose': {'state': 'CA', 'zip_range': (95101, 95299)}
    }
    
    customers = []
    customer_id = 10001
    
    for segment, props in SEGMENTS.items():
        for _ in range(props['count']):
            city = random.choice(list(cities.keys()))
            zip_start, zip_end = cities[city]['zip_range']
            
            income = np.random.uniform(props['income_range'][0], props['income_range'][1])
            
            customer = {
                'customer_id': f'CUST{customer_id:05d}',
                'first_name': random.choice(first_names),
                'last_name': random.choice(last_names),
                'age': np.random.randint(18, 75),
                'gender': random.choice(['M', 'F', 'O']),
                'email': f"{random.choice(first_names).lower()}.{random.choice(last_names).lower()}{random.randint(1,999)}@email.com",
                'phone': f"+1{random.randint(2000000000, 9999999999)}",
                'city': city,
                'state': cities[city]['state'],
                'zip_code': np.random.randint(zip_start, zip_end),
                'segment': segment,
                'annual_income': round(income, 2),
                'credit_score': int(np.clip(np.random.normal(680, 80), 300, 850)),
                'employment_type': random.choice(['Salaried', 'Self-Employed', 'Business Owner', 'Retired', 'Freelancer']),
                'years_at_job': np.random.randint(0, 30),
                'homeownership': random.choice(['Owned', 'Rented', 'Mortgaged']),
                'marital_status': random.choice(['Single', 'Married', 'Divorced', 'Widowed']),
                'dependent_count': np.random.randint(0, 5),
                'registration_date': (datetime.now() - timedelta(days=np.random.randint(30, 2555))).strftime('%Y-%m-%d'),
                'last_activity_date': (datetime.now() - timedelta(days=np.random.randint(0, 90))).strftime('%Y-%m-%d'),
                'customer_tier': random.choice(['Bronze', 'Silver', 'Gold', 'Platinum', 'Diamond']) if segment == 'Premium' else random.choice(['Bronze', 'Silver', 'Gold']),
                'churn_risk': random.choice(['Low', 'Medium', 'High']) if random.random() > 0.7 else 'Low'
            }
            customers.append(customer)
            customer_id += 1
    
    return pd.DataFrame(customers)

def generate_transactions(customers):
    """Generate transaction data"""
    merchants = {
        'Grocery': ['Whole Foods', 'Trader Joes', 'Safeway', 'Kroger', 'Walmart', 'Costco', 'Aldi'],
        'Dining': ['McDonalds', 'Starbucks', 'Chipotle', 'Subway', 'Dominos', 'Pizza Hut', 'Olive Garden'],
        'Shopping': ['Amazon', 'Target', 'Walmart', 'Best Buy', 'Apple Store', 'Nike', 'Nordstrom'],
        'Gas': ['Shell', 'Chevron', 'Exxon', 'BP', 'Texaco', 'Costco Gas'],
        'Entertainment': ['Netflix', 'Spotify', 'Disney+', 'AMC Theatres', 'Steam', 'PlayStation'],
        'Travel': ['United Airlines', 'Marriott', 'Airbnb', 'Delta', 'Hilton', 'Uber', 'Lyft'],
        'Utilities': ['Electric Company', 'Water Utility', 'Gas Company', 'Internet Provider'],
        'Healthcare': ['CVS Pharmacy', 'Walgreens', 'Hospital', 'Medical Clinic', 'Dentist'],
        'Education': ['Online Course', 'Udemy', 'Coursera', 'Tuition Payment'],
        'Insurance': ['Car Insurance', 'Home Insurance', 'Life Insurance', 'Health Insurance']
    }
    
    transactions = []
    transaction_id = 100001
    
    for _ in range(N_TRANSACTIONS):
        customer = customers.iloc[random.randint(0, len(customers)-1)]
        category = random.choice(list(merchants.keys()))
        merchant = random.choice(merchants[category])
        
        # Amount based on category
        amount_ranges = {
            'Grocery': (10, 300), 'Dining': (5, 150), 'Shopping': (10, 1000),
            'Gas': (30, 100), 'Entertainment': (5, 100), 'Travel': (50, 2000),
            'Utilities': (50, 300), 'Healthcare': (20, 500), 'Education': (10, 2000),
            'Insurance': (50, 500)
        }
        
        amount = round(np.random.uniform(*amount_ranges[category]), 2)
        
        transaction = {
            'transaction_id': f'TXN{transaction_id:08d}',
            'customer_id': customer['customer_id'],
            'transaction_date': (datetime.now() - timedelta(days=np.random.randint(0, 365))).strftime('%Y-%m-%d'),
            'transaction_time': f"{np.random.randint(0,24):02d}:{np.random.randint(0,60):02d}:{np.random.randint(0,60):02d}",
            'merchant': merchant,
            'category': category,
            'amount': amount,
            'currency': 'USD',
            'payment_method': random.choice(['Debit Card', 'Credit Card', 'Cash', 'UPI', 'Bank Transfer']),
            'location': customer['city'],
            'is_online': random.choice([True, False]),
            'is_recurring': True if random.random() < 0.15 else False,
            'status': 'Completed' if random.random() > 0.02 else 'Declined'
        }
        transactions.append(transaction)
        transaction_id += 1
    
    return pd.DataFrame(transactions)

def generate_loans(customers):
    """Generate loan data"""
    loan_types = ['Personal Loan', 'Home Loan', 'Car Loan', 'Business Loan', 'Education Loan']
    
    loans = []
    loan_id = 20001
    
    for _ in range(N_LOANS):
        customer = customers.iloc[random.randint(0, len(customers)-1)]
        loan_type = random.choice(loan_types)
        
        if loan_type == 'Home Loan':
            principal = np.random.uniform(150000, 850000)
            tenure = np.random.randint(10, 30)
        elif loan_type == 'Car Loan':
            principal = np.random.uniform(15000, 75000)
            tenure = np.random.randint(3, 7)
        elif loan_type == 'Business Loan':
            principal = np.random.uniform(50000, 500000)
            tenure = np.random.randint(3, 10)
        elif loan_type == 'Education Loan':
            principal = np.random.uniform(10000, 100000)
            tenure = np.random.randint(5, 15)
        else:
            principal = np.random.uniform(5000, 50000)
            tenure = np.random.randint(1, 5)
        
        interest_rate = np.random.uniform(4.5, 18)
        emi = round(principal * (interest_rate/1200) * (1 + interest_rate/1200)**tenure / ((1 + interest_rate/1200)**tenure - 1), 2)
        
        start_date = datetime.now() - timedelta(days=np.random.randint(30, 1825))
        
        loan = {
            'loan_id': f'LOAN{loan_id:05d}',
            'customer_id': customer['customer_id'],
            'loan_type': loan_type,
            'principal_amount': round(principal, 2),
            'interest_rate': round(interest_rate, 2),
            'tenure_months': tenure * 12,
            'emi_amount': emi,
            'disbursement_date': start_date.strftime('%Y-%m-%d'),
            'end_date': (start_date + timedelta(days=tenure*365)).strftime('%Y-%m-%d'),
            'outstanding_amount': round(principal * np.random.uniform(0.3, 0.95), 2),
            'loan_status': random.choice(['Active', 'Active', 'Active', 'Active', 'Fully Paid', 'Default', 'Foreclosed']),
            'credit_score_at_loan': int(np.clip(np.random.normal(680, 80), 300, 850)),
            'collateral_value': round(principal * np.random.uniform(1.2, 2.0), 2) if loan_type in ['Home Loan', 'Car Loan'] else 0,
            'purpose': random.choice(['Debt Consolidation', 'Home Purchase', 'Business Expansion', 'Education', 'Vehicle Purchase', 'Medical Emergency', 'Wedding', 'Vacation']),
            'application_channel': random.choice(['Online', 'Branch', 'Referral', 'Third Party'])
        }
        loans.append(loan)
        loan_id += 1
    
    return pd.DataFrame(loans)

def generate_credit_cards(customers):
    """Generate credit card data"""
    card_types = ['Visa Platinum', 'Visa Gold', 'Mastercard Gold', 'Mastercard Platinum', 'American Express Gold', 'American Express Platinum']
    
    cards = []
    card_id = 30001
    
    for _ in range(N_CREDIT_CARDS):
        customer = customers.iloc[random.randint(0, len(customers)-1)]
        
        card = {
            'card_id': f'CARD{card_id:06d}',
            'customer_id': customer['customer_id'],
            'card_type': random.choice(card_types),
            'credit_limit': round(np.random.uniform(5000, 50000), 2),
            'available_credit': round(np.random.uniform(1000, 45000), 2),
            'outstanding_balance': round(np.random.uniform(0, 15000), 2),
            'card_status': random.choice(['Active', 'Active', 'Active', 'Blocked', 'Closed']),
            'card_issued_date': (datetime.now() - timedelta(days=np.random.randint(30, 1095))).strftime('%Y-%m-%d'),
            'expiry_date': (datetime.now() + timedelta(days=np.random.randint(30, 1095))).strftime('%Y-%m-%d'),
            'annual_fee': random.choice([0, 95, 195, 250, 450]),
            'reward_points': np.random.randint(0, 50000),
            'cashback_earned': round(np.random.uniform(0, 500), 2),
            'transactions_count': np.random.randint(0, 500),
            'avg_utilization': round(np.random.uniform(5, 85), 2),
            'payment_behavior': random.choice(['Always Paid Full', 'Sometimes Partial', 'Minimum Payment', 'Revolving'])
        }
        cards.append(card)
        card_id += 1
    
    return pd.DataFrame(cards)

def generate_investments(customers):
    """Generate investment data"""
    investment_types = ['Stocks', 'Mutual Funds', 'Fixed Deposits', 'Bonds', 'ETFs', 'Cryptocurrency', 'Real Estate', 'Gold']
    
    investments = []
    investment_id = 40001
    
    for _ in range(N_INVESTMENTS):
        customer = customers.iloc[random.randint(0, len(customers)-1)]
        inv_type = random.choice(investment_types)
        
        if inv_type == 'Real Estate':
            current_value = np.random.uniform(100000, 1000000)
            invested_amount = current_value * np.random.uniform(0.7, 1.0)
        elif inv_type == 'Cryptocurrency':
            current_value = np.random.uniform(500, 50000)
            invested_amount = current_value * np.random.uniform(0.5, 1.5)
        else:
            current_value = np.random.uniform(1000, 100000)
            invested_amount = current_value * np.random.uniform(0.6, 1.2)
        
        investment = {
            'investment_id': f'INV{investment_id:06d}',
            'customer_id': customer['customer_id'],
            'investment_type': inv_type,
            'invested_amount': round(invested_amount, 2),
            'current_value': round(current_value, 2),
            'returns_percent': round(((current_value - invested_amount) / invested_amount) * 100, 2),
            'purchase_date': (datetime.now() - timedelta(days=np.random.randint(30, 1825))).strftime('%Y-%m-%d'),
            'risk_level': random.choice(['Low', 'Medium', 'High']),
            'investment_goal': random.choice(['Retirement', 'Wealth Building', 'Emergency Fund', 'Child Education', 'House Purchase', 'Marriage']),
            'holding_period': random.choice(['Short-term', 'Medium-term', 'Long-term']),
            'dividendEarned': round(np.random.uniform(0, 5000), 2),
            'auto_invest': True if random.random() < 0.3 else False,
            'nominee': random.choice(['Self', 'Spouse', 'Parent', 'Child', 'Sibling'])
        }
        investments.append(investment)
        investment_id += 1
    
    return pd.DataFrame(investments)

print("Generating financial dataset...")
print("=" * 50)

# Generate all tables
customers = generate_customers()
print("Generated", len(customers), "customer records")

transactions = generate_transactions(customers)
print("Generated", len(transactions), "transaction records")

loans = generate_loans(customers)
print("Generated", len(loans), "loan records")

credit_cards = generate_credit_cards(customers)
print("Generated", len(credit_cards), "credit card records")

investments = generate_investments(customers)
print("Generated", len(investments), "investment records")

# Save to CSV
customers.to_csv('financial_customers.csv', index=False)
transactions.to_csv('financial_transactions.csv', index=False)
loans.to_csv('financial_loans.csv', index=False)
credit_cards.to_csv('financial_credit_cards.csv', index=False)
investments.to_csv('financial_investments.csv', index=False)

print("=" * 50)
print("All files saved successfully!")
print("")
print("File sizes:")
print("- financial_customers.csv:", len(customers), "rows")
print("- financial_transactions.csv:", len(transactions), "rows")
print("- financial_loans.csv:", len(loans), "rows")
print("- financial_credit_cards.csv:", len(credit_cards), "rows")
print("- financial_investments.csv:", len(investments), "rows")
