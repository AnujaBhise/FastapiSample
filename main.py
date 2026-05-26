from fastapi import FastAPI,Depends
from models import Product
from database import session,engine
from fastapi.middleware.cors import CORSMiddleware
import database_models
from sqlalchemy.orm import Session
app = FastAPI() 
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_methods = ["*"]
)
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

    count = db.query(database_models.Product).count
    if count ==0:
        for item in products:
            db.add(database_models.Product(**item.model_dump()))
    db.commit()
def get_db():
    db=session()
    try: 
        yield db
    finally:
        db.close()
init_db()
@app.get("/products")
def get_all_products(db:Session = Depends(get_db)):
    #db =session()
    #db.query()
    db_products = db.query(database_models.Product).all()
    #return products
    return db_products
@app.get("/products/{id}")
def get_product_by_id(id:int,db:Session = Depends(get_db)):
    # for item in products:
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return "Product not found"

@app.post("/products")
def add_new_product(productDetails:Product,db:Session = Depends(get_db)):
    # products.append(productDetails)
    db.add(database_models.Product(**productDetails.model_dump()))
    db.commit()
    return productDetails

@app.put("/products/{id}")
def update_product(id:int,productToUpdate:Product,db:Session = Depends(get_db)):
    # for i in range(len(products)):
    #     if products[i].id == id:
    #         products[i] = productToUpdate
    #         return "Produtc Updated"   
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = productToUpdate.name
        db_product.description=productToUpdate.description
        db_product.price= productToUpdate.price
        db_product.quantity= productToUpdate.quantity
        db.commit()
        return "Product updated successfully"

    else:
        return "Product not found  to update"

@app.delete("/products/{id}")
def delete_product(id:int,db:Session = Depends(get_db)):
    # for i in range(len(products)):
    #     if products[i].id == id:
    #         # products.remove(products[i])
    #         del products[i]
    #         return "Produtc Deleted"   
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully"
    return "Product not found  to delete"