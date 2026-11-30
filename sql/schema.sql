CREATE SCHEMA IF NOT EXISTS reporting;

CREATE TABLE IF NOT EXISTS reporting.customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL,
    country_code CHAR(2) NOT NULL
);

CREATE TABLE IF NOT EXISTS reporting.products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS reporting.orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES reporting.customers(customer_id),
    ordered_at DATE NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('completed', 'cancelled', 'refunded'))
);

CREATE TABLE IF NOT EXISTS reporting.order_items (
    order_id INTEGER NOT NULL REFERENCES reporting.orders(order_id),
    product_id INTEGER NOT NULL REFERENCES reporting.products(product_id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(10, 2) NOT NULL CHECK (unit_price >= 0),
    discount_pct NUMERIC(5, 2) NOT NULL DEFAULT 0 CHECK (discount_pct BETWEEN 0 AND 100),
    PRIMARY KEY (order_id, product_id)
);

CREATE INDEX IF NOT EXISTS idx_reporting_orders_date_status
    ON reporting.orders (ordered_at, status);