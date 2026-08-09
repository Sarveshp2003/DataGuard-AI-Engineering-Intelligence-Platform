CREATE DATABASE IF NOT EXISTS dataguard_legacy;

USE dataguard_legacy;


-- ============================================
-- CUSTOMERS
-- ============================================

CREATE TABLE customers (
                           id BIGINT NOT NULL AUTO_INCREMENT,
                           first_name VARCHAR(100) NOT NULL,
                           last_name VARCHAR(100) NOT NULL,
                           email VARCHAR(255) NOT NULL,
                           phone VARCHAR(30),
                           city VARCHAR(100),
                           state VARCHAR(100),
                           country VARCHAR(100),
                           created_at DATETIME NOT NULL,
                           updated_at DATETIME,

                           PRIMARY KEY (id),
                           UNIQUE KEY uk_customers_email (email)
);


-- ============================================
-- PRODUCTS
-- ============================================

CREATE TABLE products (
                          id BIGINT NOT NULL AUTO_INCREMENT,
                          product_name VARCHAR(255) NOT NULL,
                          category VARCHAR(100),
                          price DECIMAL(12,2) NOT NULL,
                          stock_quantity INT NOT NULL,
                          created_at DATETIME NOT NULL,
                          updated_at DATETIME,

                          PRIMARY KEY (id)
);


-- ============================================
-- ORDERS
-- ============================================

CREATE TABLE orders (
                        id BIGINT NOT NULL AUTO_INCREMENT,
                        customer_id BIGINT NOT NULL,
                        order_date DATETIME NOT NULL,
                        status VARCHAR(50) NOT NULL,
                        total_amount DECIMAL(12,2) NOT NULL,
                        created_at DATETIME NOT NULL,
                        updated_at DATETIME,

                        PRIMARY KEY (id),

                        CONSTRAINT fk_orders_customer
                            FOREIGN KEY (customer_id)
                                REFERENCES customers(id),

                        INDEX idx_orders_customer_id (customer_id)
);


-- ============================================
-- ORDER ITEMS
-- ============================================

CREATE TABLE order_items (
                             id BIGINT NOT NULL AUTO_INCREMENT,
                             order_id BIGINT NOT NULL,
                             product_id BIGINT NOT NULL,
                             quantity INT NOT NULL,
                             unit_price DECIMAL(12,2) NOT NULL,
                             total_price DECIMAL(12,2) NOT NULL,

                             PRIMARY KEY (id),

                             CONSTRAINT fk_order_items_order
                                 FOREIGN KEY (order_id)
                                     REFERENCES orders(id),

                             CONSTRAINT fk_order_items_product
                                 FOREIGN KEY (product_id)
                                     REFERENCES products(id),

                             INDEX idx_order_items_order_id (order_id),
                             INDEX idx_order_items_product_id (product_id)
);


-- ============================================
-- PAYMENTS
-- ============================================

CREATE TABLE payments (
                          id BIGINT NOT NULL AUTO_INCREMENT,
                          order_id BIGINT NOT NULL,
                          payment_method VARCHAR(50),
                          payment_status VARCHAR(50),
                          amount DECIMAL(12,2),
                          transaction_date DATETIME,

                          PRIMARY KEY (id),

                          CONSTRAINT fk_payments_order
                              FOREIGN KEY (order_id)
                                  REFERENCES orders(id),

                          INDEX idx_payments_order_id (order_id)
);