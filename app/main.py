from fastapi import FastAPI
from app.services.customer import (
    create_customer,
    get_customer,
    get_all_customers,
    update_customer,
    delete_customer,
)
from app.services.products import (
    create_product,
    get_product,
    get_all_products,
    update_product,
    delete_product,
)
from app.models.customer import Customer
from app.models.product import Product

app = FastAPI()

# Health check endpoint
@app.get("/")
async def root():
    return {"message": "Hello World"}

#--------------------------- Customer endpoints---------------------------

@app.post("/createCustomers")
async def create(customer: Customer):
    return create_customer(customer)


@app.get("/getCustomers")
async def get_all():
    return get_all_customers()


@app.get("/getCustomer/{customer_id}")
async def get(customer_id: str):
    return get_customer(customer_id)


@app.put("/updateCustomer/{customer_id}")
async def update(customer_id: str, customer: Customer):
    return update_customer(customer_id, customer)


@app.delete("/deleteCustomer/{customer_id}")
async def delete(customer_id: str):
    return delete_customer(customer_id)




#--------------------------- Product endpoints---------------------------
@app.post("/createProducts")
async def createProduct(product: Product):
    return create_product(product)


@app.get("/getProducts")
async def getAllProducts():
    return get_all_products()


@app.get("/getProduct/{product_id}")
async def getProducts(product_id: str):
    return get_product(product_id)


@app.put("/updateProduct/{product_id}")
async def updateProduct(product_id: str, product: Product):
    return update_product(product_id, product)


@app.delete("/deleteProduct/{product_id}")
async def deleteProduct(product_id: str):
    return delete_product(product_id)
