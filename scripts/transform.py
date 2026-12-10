import json
import os
import pandas as pd
import numpy as np


raw_dir= os.path.join(os.path.dirname(os.path.dirname(__file__)),"data/raw/products_raw.json")

processed_dir= os.path.join(os.path.dirname(os.path.dirname(__file__)),"data/processed")

os.makedirs(processed_dir,exist_ok=True)

try:

    with open(raw_dir,"r") as file:

        data=json.load(file)

    products= data.get("products")

    products_df= pd.DataFrame(products)

    dimensions_df= pd.json_normalize(products_df["dimensions"].apply(lambda x: x if isinstance(x,dict) else {}))

    products_df=pd.concat([products_df.drop(columns=["dimensions"]),dimensions_df],axis=1)

    reorder_cols=list(products_df.columns[0:12]) + list(products_df.columns[21:]) + list(products_df.columns[12:21])

    products_df=products_df[reorder_cols]

    reviews_list=[]

    for product in products:

        product_id=product.get("id")

        for review in product.get("reviews",[]):

            reviews_list.append({"product_id":product_id,
                                 "reviewerName":review.get("reviewerName"),
                                 "reviewerEmail":review.get("reviewerEmail"),
                                 "rating":review.get("rating"),
                                 "comment":review.get("comment"),
                                 "date":review.get("date")})


    reviews_df=pd.DataFrame(reviews_list)

    reviews_df.insert(0,"review_id",range(1,len(reviews_df)+1))

    reviews_df["date"]= pd.to_datetime(reviews_df["date"],errors="coerce")



    products_df=products_df.drop(columns=["reviews"])


    category_list=[]

    category_item= list(products_df["category"].unique())

    for i in range(1,len(category_item)+1):


        category_list.append({"category_id":i,"category":category_item[i-1]})

    category_df=pd.DataFrame(category_list)

    category_list=[]
    category_id_list= list(category_df["category_id"])
    categories= list(category_df["category"])

    for i in range(len(categories)):

        category_list.append((category_id_list[i],categories[i]))

    products_category_list= list(products_df["category"])

    products_category_id_list=[]

    for categry in products_category_list:

        for cat in category_list:

            if cat[1]==categry:

                products_category_id_list.append(cat[0])
                break

        else:

            products_category_id_list.append(np.nan)





    products_df["category_id"]= products_category_id_list



    reorder_cols= list(products_df.columns[0:3])+ [products_df.columns[23]]+ list(products_df.columns[4:23])

    products_df=products_df[reorder_cols]

    products_df["brand"]=products_df["brand"].fillna("Unknown")

    products_df=products_df.drop_duplicates(subset=["id","title","description","category_id"],ignore_index=True)

    products_df.columns= products_df.columns.str.lower().str.strip()

    products_df=products_df.rename(columns={"id":"product_id","title":"product_name","description":"product_description"})


    products_df.to_csv(f"{processed_dir}/products.csv",index=False)

    reviews_df.to_csv(f"{processed_dir}/reviews.csv",index=False)

    category_df.to_csv(f"{processed_dir}/category.csv",index=False)

    print("transformation completed")






except FileNotFoundError:

    print("File Not Found Error")

except KeyError:

    print("Key does not exist")

except Exception:

    print("Unexpected error occurred")


