from fastapi import FastAPI
from models import Product
from database import session,engine
import database_models

app = FastAPI() 

database_models.Base.metadata.create_all(bind=engine)
@app.get("/")
def greet():
    return"Welcome to oython "

products = [
    Product(id=1, name="Phone", description="Budget Phone", quantity=99, price=10),
    Product(id=2, name="Laptop", description="Gaming Laptop", quantity=45, price=850),
    Product(id=3, name="Headphones", description="Wireless Headphones", quantity=120, price=35),
    Product(id=4, name="Keyboard", description="Mechanical Keyboard", quantity=60, price=55),
    Product(id=5, name="Mouse", description="Wireless Mouse", quantity=80, price=25),
]

def init_db():
    db=session()

    count = db.query(database_models.item).count
    if count ==0:
        for item in products:
            db.add(database_models.Product(**item.model_dump()))
    db.commit()
init_db()
@app.get("/products")
def get_all_products():
    # return products
    db =session()
    db.query()

@app.get("/product/{id}")
def get_product_by_id(id:int):
    for item in products:
        if item.id == id:
            return products[id-1]
    return "Product not found"

@app.post("/products")
def add_new_product(productDetails:Product):
    products.append(productDetails)
    return productDetails

@app.put("/product")
def update_product(id:int,productToUpdate:Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = productToUpdate
            return "Produtc Updated"   
    return "Product not found  to update"

@app.delete("/product")
def delete_product(id:int):
    for i in range(len(products)):
        if products[i].id == id:
            # products.remove(products[i])
            del products[i]
            return "Produtc Deleted"   
    return "Product not found  to delete"