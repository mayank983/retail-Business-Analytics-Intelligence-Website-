USE retailpulse;

INSERT INTO categories (category_name) VALUES
('Electronics'),
('Clothing'),
('Grocery'),
('Furniture'),
('Beauty'),
('Sports'),
('Home Appliances')
ON DUPLICATE KEY UPDATE category_name = category_name;

INSERT INTO regions (region_name, state, city) VALUES
('North', 'Delhi', 'Delhi'),
('West', 'Maharashtra', 'Mumbai'),
('South', 'Karnataka', 'Bengaluru'),
('North', 'Uttar Pradesh', 'Lucknow'),
('West', 'Gujarat', 'Ahmedabad'),
('North', 'Rajasthan', 'Jaipur'),
('South', 'Tamil Nadu', 'Chennai'),
('East', 'West Bengal', 'Kolkata'),
('South', 'Telangana', 'Hyderabad'),
('North', 'Haryana', 'Gurugram'),
('North', 'Punjab', 'Chandigarh'),
('South', 'Kerala', 'Kochi')
ON DUPLICATE KEY UPDATE region_name = region_name;

INSERT INTO customers (customer_id, customer_name, email, city, state, region, customer_segment)
VALUES
('CUST001', 'Aarav Sharma', 'aarav@example.com', 'Delhi', 'Delhi', 'North', 'High Value'),
('CUST002', 'Priya Nair', 'priya@example.com', 'Bengaluru', 'Karnataka', 'South', 'Medium Value'),
('CUST003', 'Rohit Mehta', 'rohit@example.com', 'Mumbai', 'Maharashtra', 'West', 'High Value'),
('CUST004', 'Sneha Verma', 'sneha@example.com', 'Lucknow', 'Uttar Pradesh', 'North', 'Low Value'),
('CUST005', 'Karan Patel', 'karan@example.com', 'Ahmedabad', 'Gujarat', 'West', 'Medium Value')
ON DUPLICATE KEY UPDATE customer_name = customer_name;

INSERT INTO products (product_id, product_name, category_id, subcategory, cost_price, selling_price)
VALUES
('PROD001', 'Laptop', 1, 'Computing', 42000, 55000),
('PROD002', 'Smartphone', 1, 'Mobiles', 18000, 24999),
('PROD003', 'Headphones', 1, 'Audio', 2200, 3500),
('PROD004', 'Television', 1, 'Display', 28000, 39000),
('PROD005', 'T-Shirt', 2, 'Apparel', 450, 799),
('PROD006', 'Jeans', 2, 'Denim', 900, 1499),
('PROD007', 'Rice', 3, 'Staples', 40, 60),
('PROD008', 'Cooking Oil', 3, 'Staples', 90, 140),
('PROD009', 'Sofa', 4, 'Living Room', 18000, 26000),
('PROD010', 'Office Chair', 4, 'Furniture', 3000, 5200),
('PROD011', 'Washing Machine', 7, 'Laundry', 22000, 31000),
('PROD012', 'Refrigerator', 7, 'Appliances', 25000, 36000),
('PROD013', 'Cricket Bat', 6, 'Sports', 1200, 2100),
('PROD014', 'Face Cream', 5, 'Skincare', 220, 420)
ON DUPLICATE KEY UPDATE product_name = product_name;

INSERT INTO inventory (product_id, current_stock, minimum_stock, maximum_stock, last_updated)
VALUES
('PROD001', 120, 40, 180, NOW()),
('PROD002', 90, 45, 200, NOW()),
('PROD003', 200, 60, 300, NOW()),
('PROD004', 70, 20, 130, NOW()),
('PROD005', 300, 120, 450, NOW()),
('PROD006', 240, 80, 320, NOW()),
('PROD007', 500, 200, 700, NOW()),
('PROD008', 350, 100, 500, NOW()),
('PROD009', 35, 15, 80, NOW()),
('PROD010', 150, 40, 200, NOW()),
('PROD011', 60, 25, 100, NOW()),
('PROD012', 55, 20, 120, NOW()),
('PROD013', 110, 30, 200, NOW()),
('PROD014', 260, 90, 400, NOW())
ON DUPLICATE KEY UPDATE current_stock = current_stock;

INSERT INTO sales (order_id, order_date, customer_id, customer_name, product_id, product_name, category, subcategory, quantity, sales, cost, profit, discount, region, state, city, payment_method, customer_segment)
VALUES
('ORD001', '2025-01-05', 'CUST001', 'Aarav Sharma', 'PROD001', 'Laptop', 'Electronics', 'Computing', 1, 55000, 42000, 13000, 1200, 'North', 'Delhi', 'Delhi', 'UPI', 'High Value'),
('ORD002', '2025-01-12', 'CUST002', 'Priya Nair', 'PROD006', 'Jeans', 'Clothing', 'Denim', 2, 2998, 1800, 1198, 300, 'South', 'Karnataka', 'Bengaluru', 'Card', 'Medium Value'),
('ORD003', '2025-02-15', 'CUST003', 'Rohit Mehta', 'PROD011', 'Washing Machine', 'Home Appliances', 'Laundry', 1, 31000, 22000, 9000, 1500, 'West', 'Maharashtra', 'Mumbai', 'Card', 'High Value'),
('ORD004', '2025-03-10', 'CUST004', 'Sneha Verma', 'PROD007', 'Rice', 'Grocery', 'Staples', 12, 720, 480, 240, 50, 'North', 'Uttar Pradesh', 'Lucknow', 'Cash', 'Low Value'),
('ORD005', '2025-04-20', 'CUST005', 'Karan Patel', 'PROD014', 'Face Cream', 'Beauty', 'Skincare', 4, 1680, 880, 800, 180, 'West', 'Gujarat', 'Ahmedabad', 'UPI', 'Medium Value')
ON DUPLICATE KEY UPDATE sales = sales;
