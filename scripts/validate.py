import os
import pandas as pd


processed_folder= os.path.join(os.path.dirname(os.path.dirname(__file__)),"data/processed")

products=os.path.join(processed_folder,"products.csv")
reviews=os.path.join(processed_folder,"reviews.csv")
category=os.path.join(processed_folder,"category.csv")

products=pd.read_csv(products)
reviews=pd.read_csv(reviews)
category=pd.read_csv(category)


print("products")
print("\n")

print(f"rows--> {len(products)}")
print(f"columns--> {len(products.columns)}")

print(".................................................................")

print("\n")

print("reviews")
print("\n")

print(f"rows--> {len(reviews)}")
print(f"columns--> {len(reviews.columns)}")

print("..................................................................")
print("\n")

print("category")
print("\n")

print(f"rows--> {len(category)}")
print(f"columns--> {len(category.columns)}")

print("\n")

# checking for duplicate products

duplicate_products=products[products[["product_id","product_name","product_description","category_id"]].duplicated()]

if len(duplicate_products)>0:

    print(f"{len(duplicate_products)} duplicate products exists")


else:

    print("Products are unique")

#checking missing products data

missing_products=products.isnull().sum()

print(missing_products[missing_products>0])



# Checking for duplicate product_ids

duplicate_products_ids= products[products["product_id"].duplicated()]

if len(duplicate_products_ids)>0:

    print("duplicate product_ids exists")

else:

    print("product_ids are unique")




# checking for invalid price

invalid_price=products[products["price"]<=0]

if len(invalid_price)>0:

    print(f"{len(invalid_price)} products have invalid price.")

else:

    print(f"product prices are valid")





# checking for invalid discounts

invalid_discounts=products[(products["discountpercentage"]>=100) | (products["discountpercentage"]<0)]

if len(invalid_discounts)>0:

    print(f"{len(invalid_discounts)} products have invalid discounts")

else:

    print("products have valid discount")



# Checking for invalid ratings

invalid_rating=products[(products['rating']<1) | (products['rating']>5)]

if len(invalid_rating)>0:

    print(f"{len(invalid_rating)} products have invalid ratings")

else:

    print("products have valid rating")

# Checking for invalid stocks

invalid_stocks=products[products["stock"]<0]

if len(invalid_stocks)>0:

    print(f"{len(invalid_stocks)} products have invalid stocks")

else:

    print("products have valid stocks")





# Checking for duplicate reviews

duplicate_reviews=reviews[reviews.duplicated()]

if len(duplicate_reviews)>0:

    print(f"{len(duplicate_reviews)} reviews")

else:

    print("reviews are unique")


#print(reviews.columns)

# checking for invalid review rating

invalid_review_rating=reviews[(reviews['rating']<1) | (reviews['rating']>5)]


if len(invalid_review_rating)>0:

    print(f"{len(invalid_review_rating)} invalid ratings")

else:

    print("review ratings are unique")


# checking missing review data

missing_reviews=reviews.isnull().sum()

print(missing_reviews[missing_reviews>0])

# checking for orphan reviews

orphan_reviews=reviews[~(reviews["product_id"].isin(products["product_id"]))]

if len(orphan_reviews)>0:

    print(f"{len(orphan_reviews)} reviews belongs to invalid product")

else:

    print("All reviews belong to valid product")
#Checking for duplicate category_id

duplicate_category_id=category[category["category_id"].duplicated()]

if len(duplicate_category_id)>0:

    print(f"{len(duplicate_category_id)} duplicate category_ids are found")


else:

    print("category ids are unique")

# checking for duplicate category

duplicate_category=category[category["category"].duplicated()]

if len(duplicate_category)>0:

    print(f"{len(duplicate_category)} duplicate categories")

else:

    print("categories are unique")

print(products.info())
print(reviews.info())
print(category.info())