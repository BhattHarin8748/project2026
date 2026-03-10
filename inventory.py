import streamlit as st
from pymongo import MongoClient
import pandas as pd
import numpy as np

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["inventoryDB"]
collection = db["products"]

st.title("Inventory Management System")

menu = ["Add Product", "View Products", "Update Product", "Delete Product"]
choice = st.sidebar.selectbox("Menu", menu)

# ---------------- ADD PRODUCT ----------------

if choice == "Add Product":

    st.subheader("Add New Product")

    name = st.text_input("Product Name")
    quantity = st.number_input("Quantity", min_value=0)
    price = st.number_input("Price", min_value=0.0)
    warranty = st.number_input("Warranty (Months)", min_value=0)

    if st.button("Add Product"):

        product = {
            "name": name,
            "quantity": quantity,
            "price": price,
            "warranty": warranty
        }

        collection.insert_one(product)
        st.success("Product Added Successfully")

# ---------------- VIEW PRODUCTS ----------------

elif choice == "View Products":

    st.subheader("Product List")

    data = list(collection.find({}, {"_id": 0}))

    if len(data) > 0:
        df = pd.DataFrame(data)
        st.dataframe(df)
    else:
        st.warning("No products found")

# ---------------- UPDATE PRODUCT ----------------

elif choice == "Update Product":

    st.subheader("Update Product")

    name = st.text_input("Enter Product Name")

    new_quantity = st.number_input("New Quantity", min_value=0)
    new_price = st.number_input("New Price", min_value=0.0)
    new_warranty = st.number_input("New Warranty (Months)", min_value=0)

    if st.button("Update Product"):

        result = collection.update_one(
            {"name": name},
            {"$set": {
                "quantity": new_quantity,
                "price": new_price,
                "warranty": new_warranty
            }}
        )

        if result.modified_count > 0:
            st.success("Product Updated Successfully")
        else:
            st.error("Product Not Found")

# ---------------- DELETE PRODUCT ----------------

elif choice == "Delete Product":

    st.subheader("Delete Product")

    name = st.text_input("Enter Product Name")

    if st.button("Delete Product"):

        result = collection.delete_one({"name": name})

        if result.deleted_count > 0:
            st.success("Product Deleted Successfully")
        else:
            st.error("Product Not Found")