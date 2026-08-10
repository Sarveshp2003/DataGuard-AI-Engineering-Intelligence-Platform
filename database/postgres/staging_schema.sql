CREATE SCHEMA IF NOT EXISTS staging;

CREATE TABLE IF NOT EXISTS staging.customers (
                                                 id BIGINT,
                                                 first_name VARCHAR(100),
    last_name VARCHAR(100),
    email VARCHAR(255),
    phone VARCHAR(30),
    city VARCHAR(100),
    state VARCHAR(100),
    country VARCHAR(100),
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

CREATE TABLE IF NOT EXISTS staging.products (
                                                id BIGINT,
                                                product_name VARCHAR(255),
    category VARCHAR(100),
    price NUMERIC(12,2),
    stock_quantity INTEGER,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

CREATE TABLE IF NOT EXISTS staging.orders (
                                              id BIGINT,
                                              customer_id BIGINT,
                                              order_date TIMESTAMP,
                                              status VARCHAR(50),
    total_amount NUMERIC(12,2),
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

CREATE TABLE IF NOT EXISTS staging.order_items (
                                                   id BIGINT,
                                                   order_id BIGINT,
                                                   product_id BIGINT,
                                                   quantity INTEGER,
                                                   unit_price NUMERIC(12,2),
    total_price NUMERIC(12,2),
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

CREATE TABLE IF NOT EXISTS staging.payments (
                                                id BIGINT,
                                                order_id BIGINT,
                                                payment_method VARCHAR(50),
    payment_status VARCHAR(50),
    amount NUMERIC(12,2),
    transaction_date TIMESTAMP,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );