-- =====================================================
-- FINANCIAL DATABASE SCHEMA
-- Comprehensive SQL Schema for Financial Analytics
-- =====================================================

-- =====================================================
-- CUSTOMERS TABLE
-- =====================================================
CREATE TABLE customers (
    customer_id VARCHAR(10) PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    age INT CHECK (age >= 18 AND age <= 100),
    gender CHAR(1) CHECK (gender IN ('M', 'F', 'O')),
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20),
    city VARCHAR(50),
    state CHAR(2),
    zip_code INT,
    segment VARCHAR(20) CHECK (segment IN ('Premium', 'Mass Affluent', 'Mass Market', 'Sub-prime')),
    annual_income DECIMAL(12, 2),
    credit_score INT CHECK (credit_score >= 300 AND credit_score <= 850),
    employment_type VARCHAR(20),
    years_at_job INT,
    home_ownership VARCHAR(20),
    marital_status VARCHAR(20),
    dependent_count INT,
    registration_date DATE,
    last_activity_date DATE,
    customer_tier VARCHAR(20),
    churn_risk VARCHAR(10) CHECK (churn_risk IN ('Low', 'Medium', 'High'))
);

-- =====================================================
-- TRANSACTIONS TABLE
-- =====================================================
CREATE TABLE transactions (
    transaction_id VARCHAR(15) PRIMARY KEY,
    customer_id VARCHAR(10) REFERENCES customers(customer_id),
    transaction_date DATE NOT NULL,
    transaction_time TIME,
    merchant VARCHAR(100),
    category VARCHAR(30),
    amount DECIMAL(10, 2) CHECK (amount > 0),
    currency VARCHAR(3) DEFAULT 'USD',
    payment_method VARCHAR(20),
    location VARCHAR(50),
    is_online BOOLEAN DEFAULT FALSE,
    is_recurring BOOLEAN DEFAULT FALSE,
    status VARCHAR(20) DEFAULT 'Completed'
);

-- Indexes for better query performance
CREATE INDEX idx_txn_date ON transactions(transaction_date);
CREATE INDEX idx_txn_customer ON transactions(customer_id);
CREATE INDEX idx_txn_category ON transactions(category);
CREATE INDEX idx_txn_merchant ON transactions(merchant);

-- =====================================================
-- LOANS TABLE
-- =====================================================
CREATE TABLE loans (
    loan_id VARCHAR(10) PRIMARY KEY,
    customer_id VARCHAR(10) REFERENCES customers(customer_id),
    loan_type VARCHAR(20),
    principal_amount DECIMAL(15, 2),
    interest_rate DECIMAL(5, 2),
    tenure_months INT,
    emi_amount DECIMAL(10, 2),
    disbursement_date DATE,
    end_date DATE,
    outstanding_amount DECIMAL(15, 2),
    loan_status VARCHAR(20),
    credit_score_at_loan INT,
    collateral_value DECIMAL(15, 2),
    purpose VARCHAR(50),
    application_channel VARCHAR(20)
);

CREATE INDEX idx_loan_customer ON loans(customer_id);
CREATE INDEX idx_loan_status ON loans(loan_status);
CREATE INDEX idx_loan_type ON loans(loan_type);

-- =====================================================
-- CREDIT CARDS TABLE
-- =====================================================
CREATE TABLE credit_cards (
    card_id VARCHAR(10) PRIMARY KEY,
    customer_id VARCHAR(10) REFERENCES customers(customer_id),
    card_type VARCHAR(30),
    credit_limit DECIMAL(12, 2),
    available_credit DECIMAL(12, 2),
    outstanding_balance DECIMAL(12, 2),
    card_status VARCHAR(20),
    card_issued_date DATE,
    expiry_date DATE,
    annual_fee DECIMAL(8, 2),
    reward_points INT,
    cashback_earned DECIMAL(10, 2),
    transactions_count INT,
    avg_utilization DECIMAL(5, 2),
    payment_behavior VARCHAR(30)
);

CREATE INDEX idx_card_customer ON credit_cards(customer_id);
CREATE INDEX idx_card_status ON credit_cards(card_status);

-- =====================================================
-- INVESTMENTS TABLE
-- =====================================================
CREATE TABLE investments (
    investment_id VARCHAR(10) PRIMARY KEY,
    customer_id VARCHAR(10) REFERENCES customers(customer_id),
    investment_type VARCHAR(30),
    invested_amount DECIMAL(15, 2),
    current_value DECIMAL(15, 2),
    returns_percent DECIMAL(8, 4),
    purchase_date DATE,
    risk_level VARCHAR(10),
    investment_goal VARCHAR(30),
    holding_period VARCHAR(20),
    dividend_earned DECIMAL(10, 2),
    auto_invest BOOLEAN DEFAULT FALSE,
    nominee VARCHAR(50)
);

CREATE INDEX idx_inv_customer ON investments(customer_id);
CREATE INDEX idx_inv_type ON investments(investment_type);
CREATE INDEX idx_inv_risk ON investments(risk_level);

-- =====================================================
-- SAMPLE QUERIES FOR ANALYTICS
-- =====================================================

-- 1. Customer Segmentation Analysis
SELECT 
    segment,
    COUNT(*) as customer_count,
    ROUND(AVG(annual_income), 2) as avg_income,
    ROUND(AVG(credit_score), 2) as avg_credit_score
FROM customers
GROUP BY segment
ORDER BY customer_count DESC;

-- 2. Transaction Summary by Category
SELECT 
    category,
    COUNT(*) as transaction_count,
    SUM(amount) as total_amount,
    ROUND(AVG(amount), 2) as avg_amount
FROM transactions
GROUP BY category
ORDER BY total_amount DESC;

-- 3. Loan Portfolio Analysis
SELECT 
    loan_type,
    COUNT(*) as loan_count,
    SUM(principal_amount) as total_principal,
    SUM(outstanding_amount) as total_outstanding,
    ROUND(AVG(interest_rate), 2) as avg_interest_rate
FROM loans
GROUP BY loan_type;

-- 4. Credit Card Utilization
SELECT 
    card_type,
    COUNT(*) as card_count,
    SUM(credit_limit) as total_limit,
    SUM(outstanding_balance) as total_balance,
    ROUND(AVG(avg_utilization), 2) as avg_utilization
FROM credit_cards
GROUP BY card_type;

-- 5. Investment Returns by Type
SELECT 
    investment_type,
    COUNT(*) as investment_count,
    SUM(invested_amount) as total_invested,
    SUM(current_value) as total_current_value,
    ROUND(AVG(returns_percent), 2) as avg_returns
FROM investments
GROUP BY investment_type
ORDER BY total_current_value DESC;

-- 6. High-Value Customer Analysis
SELECT 
    c.customer_id,
    c.first_name,
    c.last_name,
    c.segment,
    c.credit_score,
    SUM(t.amount) as total_spent,
    COUNT(t.transaction_id) as transaction_count
FROM customers c
JOIN transactions t ON c.customer_id = t.customer_id
GROUP BY c.customer_id, c.first_name, c.last_name, c.segment, c.credit_score
HAVING SUM(t.amount) > (
    SELECT PERCENTILE_CONT(0.90) WITHIN GROUP (ORDER BY SUM(amount))
    FROM transactions
    GROUP BY customer_id
)
ORDER BY total_spent DESC;

-- 7. Monthly Transaction Trends
SELECT 
    EXTRACT(MONTH FROM transaction_date) as month,
    COUNT(*) as transaction_count,
    SUM(amount) as total_amount
FROM transactions
GROUP BY EXTRACT(MONTH FROM transaction_date)
ORDER BY month;

-- 8. Loan Default Risk Analysis
SELECT 
    loan_status,
    COUNT(*) as count,
    ROUND(AVG(credit_score_at_loan), 2) as avg_credit_score,
    ROUND(AVG(interest_rate), 2) as avg_interest_rate
FROM loans
GROUP BY loan_status;

-- 9. Cross-Sell Opportunities (Customers with loans but no investments)
SELECT 
    c.customer_id,
    c.first_name,
    c.last_name,
    c.segment,
    COUNT(l.loan_id) as loan_count,
    COUNT(i.investment_id) as investment_count
FROM customers c
LEFT JOIN loans l ON c.customer_id = l.customer_id
LEFT JOIN investments i ON c.customer_id = i.customer_id
WHERE l.loan_id IS NOT NULL 
    AND i.investment_id IS NULL
GROUP BY c.customer_id, c.first_name, c.last_name, c.segment;

-- 10. Churn Risk Analysis
SELECT 
    churn_risk,
    COUNT(*) as customer_count,
    ROUND(AVG(credit_score), 2) as avg_credit_score,
    ROUND(AVG(annual_income), 2) as avg_income
FROM customers
GROUP BY churn_risk;
