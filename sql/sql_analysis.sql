USE ecommerce_analytics;

-- Database Overview

SELECT COUNT(*) AS "Total_products" FROM products;

SELECT COUNT(*) AS "Total_categories" FROM categories;

SELECT COUNT(*) AS "Total_reviews" FROM reviews;

-- Basic product analysis

-- products price analysis

SELECT ROUND(AVG(price),2) AS "average_price" , ROUND(MAX(price),2) AS "maximum_price" , ROUND(MIN(price),2) AS "minimum_price" 
FROM products;

-- top 10 most expensive products

SELECT product_id, product_name, price FROM products ORDER BY price DESC LIMIT 10;

-- top 10 lowest priced products

SELECT product_id, product_name, price FROM products ORDER BY price ASC LIMIT 10;

-- Category Analysis

-- Number of products in each category

SELECT c.category AS "category", COUNT(product_id) AS "product_count" FROM products p JOIN categories c
ON p.category_id=c.category_id
GROUP BY c.category_id,c.category
ORDER BY total_products DESC;

-- Average price by category

SELECT c.category AS "Category", ROUND(AVG(price),2) AS "category_average_price" FROM products p JOIN categories c
ON p.category_id=c.category_id
GROUP BY c.category_id,c.category
ORDER BY category_average_price DESC; 

-- Average rating by category

SELECT c.category AS "category", ROUND(AVG(rating),2) AS "average_category_rating" FROM products p JOIN categories c
ON p.category_id=c.category_id
GROUP BY c.category_id,c.category
ORDER BY average_category_rating DESC;

-- pricing analysis

-- above average priced products

SELECT p.product_id AS "Id", p.product_name AS "product_name", c.category AS "category", price FROM products p JOIN categories c
ON p.category_id=c.category_id
WHERE price > (SELECT AVG(price) from products);

-- products with above average price and high rating

SELECT p.product_id as "Id", p.product_name AS "product_name" , price, rating FROM products p JOIN categories c 
ON p.category_id=c.category_id
WHERE price > (SELECT AVG(price) FROM products)
and rating >=4
ORDER BY rating DESC, price DESC;

-- price ranges



-- Discount Analysis

-- Average discount by category

SELECT c.category AS "Category", ROUND(AVG(discount_percentage),2) AS "category_discount_percentage" FROM products p JOIN categories c
ON p.category_id=c.category_id
GROUP BY c.category_id,c.category
ORDER BY category_discount_percentage DESC;


-- Top 10 products by discount percentage

SELECT p.product_id AS "Id", p.product_name AS "product_name", price, p.discount_percentage AS "Discount_percentage"  
FROM products p JOIN categories c
ON p.category_id=c.category_id
ORDER BY p.discount_percentage DESC LIMIT 10;

-- Inventory Analysis

SELECT sum(stock) AS "Total stock" FROM products;

-- products with low stocks

SELECT product_id , product_name , stock FROM products
WHERE stock < 10
ORDER BY stock ASC; 

-- products with No stock;

SELECT product_id, product_name FROM products WHERE stock = 0;

-- stock by category

SELECT c.category AS "Category", SUM(stock) AS "Total_stock" FROM products p JOIN categories c
ON p.category_id= c.category_id
GROUP BY c.category_id, c.category
ORDER BY Total_stock DESC;

-- rating analysis

-- rating distribution

SELECT FLOOR(rating) as "Rating", COUNT(*) AS "product_count" FROM products 
GROUP BY FLOOR(rating);

-- highly rated products

SELECT p.product_id AS "Id",p.product_name AS "product_name" ,c.category AS "Category" ,price, rating FROM products p JOIN categories c
ON p.category_id=c.category_id
WHERE p.rating>=4.5
ORDER BY P.rating DESC;

-- low rated products

SELECT product_id, product_name, category, price, rating FROM products p JOIN categories c
ON p.category_id=c.category_id
WHERE p.rating<3
ORDER BY p.rating ASC;

-- review analysis

-- number of reviews per product

SELECT p.product_id AS "Id", p.product_name AS "product_name", COUNT(review_id) AS "review counts" FROM products p JOIN reviews r
ON p.product_id=r.product_id
GROUP BY p.product_id, p.product_name
ORDER BY `review counts` DESC ;

-- Average review rating by product

SELECT p.product_id AS "Id", p.product_name AS "product_name" , ROUND(AVG(r.rating),2) AS "average_review_rating" FROM products p JOIN reviews r
ON p.product_id=r.product_id
GROUP BY p.product_id, p.product_name
ORDER BY average_review_rating DESC;


-- products with low review ratings

SELECT p.product_id AS "Id", p.product_name AS "product_name", ROUND(AVG(r.rating),2) AS "products_review_rating" FROM products p JOIN reviews r
ON p.product_id=r.product_id
GROUP BY p.product_id,p.product_name
HAVING AVG(r.rating)<3
ORDER BY products_review_rating ASC;

-- product rating of products with low review rating

SELECT p.product_id AS "Id", product_name AS "product_name", ROUND(AVG(p.rating),2) AS "product_rating", ROUND(AVG(r.rating),2) AS "review_rating" FROM products p JOIN reviews r 
ON p.product_id = r.product_id
WHERE p.product_id IN (SELECT p.product_id AS "Id" FROM products p JOIN reviews r
ON p.product_id=r.product_id
GROUP BY p.product_id,p.product_name
HAVING AVG(r.rating)<3
)
GROUP BY p.product_id,p.product_name;

-- Brand Analysis

-- product count by brand

SELECT brand, COUNT(*) AS "product_count" FROM products GROUP BY brand
ORDER BY product_count DESC;

-- Average price by brand

SELECT brand, ROUND(AVG(price),2) AS "average_price" 
FROM products GROUP BY brand 
ORDER BY average_price DESC;

-- Ranking products based on ratings category wise

SELECT p.product_id AS "Id", c.category AS "Category" , p.product_name AS "Product_name", 
RANK() OVER(PARTITION BY c.category ORDER BY p.rating DESC) AS "Rank"
FROM products p JOIN categories c 
ON p.category_id=c.category_id;

-- Ranking each product in category by price

SELECT p.product_id AS "Id", c.category AS "Category",p.product_name AS "Product_name", 
RANK() OVER(PARTITION BY c.category ORDER BY p.price DESC) AS "Rank"
 FROM products p JOIN categories c
ON p.category_id = c.category_id;

-- Categories with above average rating

WITH category_ratings AS (SELECT c.category AS "Category", ROUND(AVG(p.rating),2) AS "category_average_rating" FROM products p JOIN categories c 
												  ON p.category_id=c.category_id
                                                  GROUP BY c.category_id,c.category)
                                                  
SELECT Category, category_average_rating FROM category_ratings WHERE category_average_rating > (SELECT AVG(rating) FROM products)
ORDER BY category_average_rating DESC;

-- High value products

SELECT p.product_id AS "Id", p.product_name AS "product_name", c.category AS "Category",price, rating, discount_percentage FROM products p JOIN categories c
ON p.category_id=c.category_id
WHERE price >(SELECT AVG(price) FROM products) AND
rating>4 AND discount_percentage>10;

-- products with high rating but low inventory

SELECT p.product_id AS "Id", p.product_name AS "product_name", c.category AS "category", rating, stock FROM products p JOIN categories c
ON p.category_id=c.category_id
WHERE rating> 4 AND stock <10; 

-- products with high ratings but low prices

SELECT product_id, product_name,category,rating,price FROM products p JOIN categories c
ON p.category_id=c.category_id
WHERE price < (SELECT AVG(price) FROM products)
AND rating >4
ORDER BY rating DESC, price DESC;

















    




