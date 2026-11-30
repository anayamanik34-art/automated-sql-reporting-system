INSERT INTO reporting.customers VALUES
(1, 'Avery Chen', 'AU'), (2, 'Jordan Smith', 'AU'),
(3, 'Sam Taylor', 'SG'), (4, 'Riley Jones', 'GB')
ON CONFLICT DO NOTHING;

INSERT INTO reporting.products VALUES
(1, 'Travel Mug', 'Home'), (2, 'Desk Lamp', 'Home'),
(3, 'Notebook Set', 'Stationery'), (4, 'Daypack', 'Outdoor')
ON CONFLICT DO NOTHING;

INSERT INTO reporting.orders VALUES
(8001, 1, '2025-01-03', 'completed'), (8002, 2, '2025-01-18', 'completed'),
(8003, 3, '2025-02-06', 'completed'), (8004, 1, '2025-02-24', 'completed'),
(8005, 4, '2025-03-02', 'completed'), (8006, 2, '2025-03-28', 'cancelled'),
(8007, 3, '2025-04-11', 'completed'), (8008, 4, '2025-04-27', 'completed')
ON CONFLICT DO NOTHING;

INSERT INTO reporting.order_items VALUES
(8001, 1, 2, 24.00, 0), (8001, 3, 1, 15.00, 0),
(8002, 4, 1, 72.00, 10), (8003, 2, 1, 49.00, 0),
(8003, 3, 2, 15.00, 0), (8004, 1, 1, 24.00, 0),
(8005, 4, 1, 72.00, 0), (8006, 2, 1, 49.00, 0),
(8007, 3, 3, 15.00, 5), (8008, 1, 1, 24.00, 0),
(8008, 4, 1, 72.00, 0)
ON CONFLICT DO NOTHING;