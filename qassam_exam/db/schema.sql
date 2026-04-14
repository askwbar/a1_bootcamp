CREATE TABLE raw_orders (
    order_id SERIAL PRIMARY KEY,
	user_id int,
	product_id int,
	quantity int,
	price float,
	status text,
    created_at TIMESTAMP
    
);