import pandas as pd
import mysql.connector
import os
from dotenv import load_dotenv


project_root= os.path.dirname(os.path.dirname(__file__))
load_dotenv(os.path.join(project_root,".env"))


processed_dir=os.path.join(os.path.dirname(os.path.dirname(__file__)),"data/processed")

category=os.path.join(processed_dir,"category.csv")
products=os.path.join(processed_dir,"products.csv")
reviews=os.path.join(processed_dir,"reviews.csv")

try:

    category_df=pd.read_csv(category)
    products_df=pd.read_csv(products)
    reviews_df=pd.read_csv(reviews)

    print(f"category--> {len(category_df)}")
    print(f"products--> {len(products_df)}")
    print(f"reviews-->  {len(reviews_df)}")

except FileNotFoundError:

    print("required csv file not found")


# Connecting to mysql

try:
    host = os.getenv("host")
    user = os.getenv("user")
    password = os.getenv("password")
    port = int(os.getenv("port"))

    connection=mysql.connector.connect(host= host,
                                       user= user,
                                       password= password,
                                       port= port)

    if connection.is_connected():

        print("Connected to MySQL successfully")

    mycursor=connection.cursor()

    mycursor.execute(""" CREATE DATABASE IF NOT EXISTS Ecommerce_analytics """)

    mycursor.execute(""" USE Ecommerce_analytics """)



    mycursor.execute(""" CREATE TABLE IF NOT EXISTS categories(
                                    category_id INT PRIMARY KEY,
                                    category    VARCHAR(100) NOT NULL)  """)



    mycursor.execute(""" CREATE TABLE IF NOT EXISTS products(
                                                    product_id INT PRIMARY KEY,
                                                    product_name VARCHAR(100),
                                                    product_description TEXT,
                                                    category_id INT,
                                                    price DECIMAL(10,2),
                                                    discount_percentage DECIMAL(4,2),
                                                    rating DECIMAL(3,2),
                                                    stock DECIMAL(10,2),
                                                    tags TEXT,
                                                    brand VARCHAR(100),
                                                    sku VARCHAR(100),
                                                    weight DECIMAL(10,2),
                                                    width DECIMAL(10,2),
                                                    height DECIMAL(10,2),
                                                    depth DECIMAL(10,2),
                                                    warranty_information VARCHAR(255),
                                                    shipping_information VARCHAR(255),
                                                    availability_status VARCHAR(100),
                                                    return_policy TEXT,
                                                    minimum_order_quantity DECIMAL(10,2),
                                                    meta TEXT,
                                                    images TEXT,
                                                    thumbnail TEXT,
                                                    FOREIGN KEY (category_id) REFERENCES categories(category_id))""")

    mycursor.execute(""" CREATE TABLE IF NOT EXISTS reviews(review_id INT PRIMARY KEY,
                                                            product_id INT,
                                                            reviewer_Name VARCHAR(100),
                                                            reviewerEmail VARCHAR(100),
                                                            rating INT,
                                                            comment TEXT,
                                                            date DATE,
                                                            FOREIGN KEY (product_id) REFERENCES products(product_id))""")

    category_query=""" INSERT INTO categories(category_id, category) VALUES (%s,%s) ON DUPLICATE KEY UPDATE category = VALUES(category) """

    category_list= []

    for _,row in category_df.iterrows():

        category_list.append((row.get("category_id"),row.get("category")))


    mycursor.executemany(category_query,category_list)




    products_query=""" INSERT INTO products(product_id,product_name,product_description,category_id,price,discount_percentage,
                                              rating,stock,tags,brand,sku,weight,width,height,depth,warranty_information,
                                                shipping_information,availability_status,return_policy,minimum_order_quantity,
                                                 meta,images,thumbnail )
                                                  VALUES(%s,%s,%s,%s,
                                                          %s,%s,%s,%s,
                                                          %s,%s,%s,%s,
                                                          %s,%s,%s,%s,
                                                          %s,%s,%s,%s,
                                                          %s,%s,%s)
                                                  ON DUPLICATE KEY UPDATE product_name=VALUES(product_name),
                                                                           product_description=VALUES(product_description),
                                                                           category_id=VALUES(category_id),
                                                                           price=VALUES(price),
                                                                           discount_percentage=VALUES(discount_percentage),
                                                                           rating=VALUES(rating),
                                                                           stock=VALUES(stock),
                                                                           tags=VALUES(tags),
                                                                           brand=VALUES(brand),
                                                                           sku=VALUES(sku),
                                                                           weight=VALUES(weight),
                                                                           width=VALUES(width),
                                                                           height=VALUES(height),
                                                                           depth=VALUES(depth),
                                                                           warranty_information=VALUES(warranty_information),
                                                                           shipping_information=VALUES(shipping_information),
                                                                           availability_status=VALUES(availability_status),
                                                                           return_policy=VALUES(return_policy),
                                                                           minimum_order_quantity=VALUES(minimum_order_quantity),
                                                                           meta=VALUES(minimum_order_quantity),
                                                                           images=VALUES(images),
                                                                           thumbnail=VALUES(thumbnail)"""

    products_list= []

    for _,row in products_df.iterrows():

        products_list.append((row.get("product_id"),
                              row.get("product_name"),
                              row.get("product_description"),
                              row.get("category_id"),
                              row.get("price"),
                              row.get("discountpercentage"),
                              row.get("rating"),
                              row.get("stock"),
                              row.get("tags"),
                              row.get("brand"),
                              row.get("sku"),
                              row.get("weight"),
                              row.get("width"),
                              row.get("height"),
                              row.get("depth"),
                              row.get("warrantyinformation"),
                              row.get("shippinginformation"),
                              row.get("availabilitystatus"),
                              row.get("returnpolicy"),
                              row.get("minimumorderquantity"),
                              row.get("meta"),
                              row.get("images"),
                              row.get("thumbnail")))



    mycursor.executemany(products_query,products_list)

    reviews_query= """ INSERT INTO reviews(review_id,
                                           product_id,
                                           reviewer_Name,
                                           reviewerEmail,
                                           rating,
                                           comment,
                                           date) VALUES (%s,%s,%s,
                                                          %s,%s,%s,
                                                          %s) 
                                           ON DUPLICATE KEY UPDATE product_id= VALUES(product_id),
                                                                    reviewer_Name=VALUES(reviewer_Name),
                                                                    reviewerEmail=VALUES(reviewerEmail),
                                                                    rating=VALUES(rating),
                                                                    comment=VALUES(comment),
                                                                    date=VALUES(date)"""

    reviews_list=[]

    for _,row in reviews_df.iterrows():

        reviews_list.append(
                             (row.get("review_id"),
                             row.get("product_id"),
                             row.get("reviewerName"),
                             row.get("reviewerEmail"),
                             row.get("rating"),
                             row.get("comment"),
                             row.get("date"))
                            )

    mycursor.executemany(reviews_query,reviews_list)

    connection.commit()

    categories_count= mycursor.execute(""" SELECT COUNT(*) FROM categories""")

    print(f"Categories --> {mycursor.fetchone()[0]}")

    products_count = mycursor.execute(""" SELECT COUNT(*) FROM products""")

    print(f"products --> {mycursor.fetchone()[0]}")

    reviews_count = mycursor.execute(""" SELECT COUNT(*) FROM reviews """)

    print(f"reviews --> {mycursor.fetchone()[0]}")


except Exception as e:

    print(e)

    if connection:

        connection.rollback()


    print(e)


if mycursor:

    mycursor.close()

if connection and connection.is_connected():

    connection.close()

