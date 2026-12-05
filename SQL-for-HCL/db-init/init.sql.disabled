-- Create custom types
CREATE TYPE order_status AS ENUM ('pending', 'processing', 'shipped', 'delivered', 'cancelled');

-- 1. Self-referencing table (for hierarchical / recursive CTE practice)
CREATE TABLE employees (
    employee_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    role VARCHAR(50) NOT NULL,
    salary NUMERIC(10, 2) NOT NULL CHECK (salary > 0),
    manager_id INT REFERENCES employees(employee_id) ON DELETE SET NULL,
    hired_at DATE NOT NULL DEFAULT CURRENT_DATE
);

-- 2. Customers table (includes NULLs and JSONB metadata for semi-structured queries)
CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    email VARCHAR(100) UNIQUE NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    country VARCHAR(50) NOT NULL,
    tier VARCHAR(20) DEFAULT 'standard' CHECK (tier IN ('standard', 'premium', 'enterprise')),
    referral_code VARCHAR(20),
    metadata JSONB DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- 3. Categories (hierarchical categories)
CREATE TABLE categories (
    category_id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL,
    parent_category_id INT REFERENCES categories(category_id) ON DELETE SET NULL
);

-- 4. Products table
CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    sku VARCHAR(30) UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    category_id INT REFERENCES categories(category_id) ON DELETE RESTRICT,
    unit_price NUMERIC(10, 2) NOT NULL CHECK (unit_price >= 0),
    stock_quantity INT NOT NULL DEFAULT 0 CHECK (stock_quantity >= 0),
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);

-- 5. Orders table (One-to-Many with customers)
CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL REFERENCES customers(customer_id) ON DELETE RESTRICT,
    status order_status NOT NULL DEFAULT 'pending',
    order_date TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    shipped_date TIMESTAMPTZ
);

-- 6. Junction / Bridge table (Many-to-Many between orders and products)
CREATE TABLE order_items (
    order_id INT NOT NULL REFERENCES orders(order_id) ON DELETE CASCADE,
    product_id INT NOT NULL REFERENCES products(product_id) ON DELETE RESTRICT,
    quantity INT NOT NULL CHECK (quantity > 0),
    unit_price_at_purchase NUMERIC(10, 2) NOT NULL CHECK (unit_price_at_purchase >= 0),
    discount_pct NUMERIC(4, 2) NOT NULL DEFAULT 0.00 CHECK (discount_pct BETWEEN 0 AND 100),
    PRIMARY KEY (order_id, product_id)
);

-- 7. Reviews table (for LEFT JOIN / anti-join practice on unreviewed products)
CREATE TABLE product_reviews (
    review_id SERIAL PRIMARY KEY,
    product_id INT NOT NULL REFERENCES products(product_id) ON DELETE CASCADE,
    customer_id INT NOT NULL REFERENCES customers(customer_id) ON DELETE CASCADE,
    rating INT NOT NULL CHECK (rating BETWEEN 1 AND 5),
    comment TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (product_id, customer_id)
);

-- ==========================================
-- SEED DATA
-- ==========================================

INSERT INTO employees (first_name, last_name, role, salary, manager_id, hired_at) VALUES
('Aarav', 'Sharma', 'VP of Engineering', 185000.00, NULL, '2021-01-15'),
('Meera', 'Nair', 'Engineering Manager', 145000.00, 1, '2021-06-01'),
('Rohan', 'Verma', 'Senior Backend Dev', 120000.00, 2, '2022-03-10'),
('Priya', 'Patel', 'Database Architect', 135000.00, 2, '2022-07-22'),
('Kabir', 'Das', 'Junior Developer', 75000.00, 3, '2024-01-08'),
('Ananya', 'Rao', 'Head of Sales', 165000.00, NULL, '2021-02-01'),
('Vikram', 'Singh', 'Account Executive', 95000.00, 6, '2023-05-14');

INSERT INTO customers (email, full_name, country, tier, referral_code, metadata, created_at) VALUES
('alice@example.com', 'Alice Johnson', 'USA', 'premium', 'REF100', '{"newsletter": true, "preferred_currency": "USD"}', NOW() - INTERVAL '180 days'),
('bob@example.com', 'Bob Smith', 'UK', 'standard', NULL, '{"newsletter": false}', NOW() - INTERVAL '150 days'),
('charlie@example.com', 'Charlie Brown', 'Canada', 'enterprise', 'REF100', '{"newsletter": true, "tax_exempt": true}', NOW() - INTERVAL '120 days'),
('diana@example.com', 'Diana Prince', 'USA', 'premium', 'REF205', '{"newsletter": true}', NOW() - INTERVAL '90 days'),
('evan@example.com', 'Evan Wright', 'Germany', 'standard', NULL, '{}', NOW() - INTERVAL '60 days'),
('fiona@example.com', 'Fiona Gallagher', 'India', 'enterprise', 'REF310', '{"newsletter": true, "account_manager": "Vikram"}', NOW() - INTERVAL '30 days'),
('george@example.com', 'George Miller', 'Australia', 'standard', NULL, '{"newsletter": false}', NOW() - INTERVAL '10 days'); -- Customer with 0 orders

INSERT INTO categories (name, parent_category_id) VALUES
('Electronics', NULL),
('Computers & Accessories', 1),
('Audio', 1),
('Home & Office', NULL),
('Ergonomic Furniture', 4);

INSERT INTO products (sku, name, category_id, unit_price, stock_quantity, is_active) VALUES
('ELEC-001', 'Mechanical Keyboard', 2, 129.99, 45, TRUE),
('ELEC-002', 'Wireless Ergonomic Mouse', 2, 79.50, 80, TRUE),
('ELEC-003', '27-inch 4K Monitor', 2, 349.00, 15, TRUE),
('AUD-001', 'Noise-Cancelling Headphones', 3, 249.99, 30, TRUE),
('AUD-002', 'USB Condenser Microphone', 3, 99.00, 0, TRUE),
('FURN-001', 'Standing Desk Frame', 5, 420.00, 10, TRUE),
('FURN-002', 'Mesh Office Chair', 5, 299.99, 22, TRUE),
('ELEC-999', 'Legacy VGA Adapter', 2, 12.00, 5, FALSE); -- Discontinued / never ordered

INSERT INTO orders (customer_id, status, order_date, shipped_date) VALUES
(1, 'delivered', NOW() - INTERVAL '45 days', NOW() - INTERVAL '43 days'),
(1, 'delivered', NOW() - INTERVAL '15 days', NOW() - INTERVAL '13 days'),
(2, 'shipped', NOW() - INTERVAL '5 days', NOW() - INTERVAL '3 days'),
(3, 'delivered', NOW() - INTERVAL '60 days', NOW() - INTERVAL '58 days'),
(3, 'processing', NOW() - INTERVAL '1 day', NULL),
(4, 'cancelled', NOW() - INTERVAL '20 days', NULL),
(5, 'delivered', NOW() - INTERVAL '10 days', NOW() - INTERVAL '8 days'),
(6, 'pending', NOW() - INTERVAL '2 hours', NULL),
(6, 'delivered', NOW() - INTERVAL '25 days', NOW() - INTERVAL '22 days');

INSERT INTO order_items (order_id, product_id, quantity, unit_price_at_purchase, discount_pct) VALUES
(1, 1, 1, 129.99, 0.00),
(1, 2, 1, 79.50, 10.00),
(2, 4, 1, 249.99, 0.00),
(3, 2, 2, 79.50, 5.00),
(4, 3, 3, 349.00, 15.00),
(4, 6, 2, 420.00, 10.00),
(5, 1, 5, 129.99, 10.00),
(5, 7, 5, 299.99, 12.00),
(6, 4, 1, 249.99, 0.00),
(7, 5, 1, 99.00, 0.00),
(8, 3, 2, 349.00, 5.00),
(9, 6, 1, 420.00, 0.00),
(9, 7, 1, 299.99, 5.00);

INSERT INTO product_reviews (product_id, customer_id, rating, comment) VALUES
(1, 1, 5, 'Tactile switches feel great for coding.'),
(2, 1, 4, 'Comfortable grip, battery lasts months.'),
(4, 1, 5, 'Blocks out office noise completely.'),
(3, 3, 5, 'Crisp text clarity and great color accuracy.'),
(6, 3, 4, 'Sturdy motors, takes a bit of time to assemble.'),
(5, 5, 3, 'Good audio quality, picks up some room echo.');

-- Create a basic index for query plan (EXPLAIN ANALYZE) practice
CREATE INDEX idx_orders_customer_id ON orders(customer_id);
