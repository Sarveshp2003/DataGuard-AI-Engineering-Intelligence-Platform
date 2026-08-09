USE dataguard_legacy;

-- ============================================
-- CUSTOMERS
-- ============================================

INSERT INTO customers
(first_name, last_name, email, phone, city, state, country, created_at, updated_at)
VALUES
    ('Amit', 'Sharma', 'amit.sharma@example.com', '9876543210', 'Pune', 'Maharashtra', 'India', NOW(), NOW()),
    ('Priya', 'Patel', 'priya.patel@example.com', '9876543211', 'Mumbai', 'Maharashtra', 'India', NOW(), NOW()),
    ('Rahul', 'Verma', 'rahul.verma@example.com', '9876543212', 'Delhi', 'Delhi', 'India', NOW(), NOW()),
    ('Sneha', 'Joshi', 'sneha.joshi@example.com', '9876543213', 'Nagpur', 'Maharashtra', 'India', NOW(), NOW()),
    ('Arjun', 'Mehta', 'arjun.mehta@example.com', '9876543214', 'Bengaluru', 'Karnataka', 'India', NOW(), NOW());


-- ============================================
-- PRODUCTS
-- ============================================

INSERT INTO products
(product_name, category, price, stock_quantity, created_at, updated_at)
VALUES
    ('Laptop Pro 15', 'Electronics', 85000.00, 25, NOW(), NOW()),
    ('Wireless Mouse', 'Accessories', 1200.00, 100, NOW(), NOW()),
    ('Mechanical Keyboard', 'Accessories', 4500.00, 50, NOW(), NOW()),
    ('USB-C Hub', 'Accessories', 2500.00, 75, NOW(), NOW()),
    ('Monitor 27 Inch', 'Electronics', 22000.00, 30, NOW(), NOW());


-- ============================================
-- ORDERS
-- ============================================

INSERT INTO orders
(customer_id, order_date, status, total_amount, created_at, updated_at)
VALUES
    (1, '2026-08-01 10:30:00', 'CONFIRMED', 86200.00, NOW(), NOW()),
    (2, '2026-08-02 11:15:00', 'SHIPPED', 4500.00, NOW(), NOW()),
    (3, '2026-08-03 14:20:00', 'DELIVERED', 24500.00, NOW(), NOW()),
    (4, '2026-08-04 09:45:00', 'PENDING', 2500.00, NOW(), NOW()),
    (5, '2026-08-05 16:10:00', 'CONFIRMED', 22000.00, NOW(), NOW());


-- ============================================
-- ORDER ITEMS
-- ============================================

INSERT INTO order_items
(order_id, product_id, quantity, unit_price, total_price)
VALUES
    (1, 1, 1, 85000.00, 85000.00),
    (1, 2, 1, 1200.00, 1200.00),

    (2, 3, 1, 4500.00, 4500.00),

    (3, 5, 1, 22000.00, 22000.00),
    (3, 2, 2, 1200.00, 2400.00),

    (4, 4, 1, 2500.00, 2500.00),

    (5, 5, 1, 22000.00, 22000.00);


-- ============================================
-- PAYMENTS
-- ============================================

INSERT INTO payments
(order_id, payment_method, payment_status, amount, transaction_date)
VALUES
    (1, 'CARD', 'SUCCESS', 86200.00, '2026-08-01 10:35:00'),
    (2, 'UPI', 'SUCCESS', 4500.00, '2026-08-02 11:20:00'),
    (3, 'CARD', 'SUCCESS', 24400.00, '2026-08-03 14:25:00'),
    (4, 'UPI', 'PENDING', 2500.00, '2026-08-04 09:50:00'),
    (5, 'CARD', 'SUCCESS', 22000.00, '2026-08-05 16:15:00');