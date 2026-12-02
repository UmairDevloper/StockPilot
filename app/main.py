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
from app.models.customer import Customer, getCustomer
from app.models.product import Product, getProduct

app = FastAPI()


# Health check endpoint
@app.get("/")
async def root():
    return {"message": "Hello World"}


# --------------------------- Customer endpoints---------------------------


@app.post("/createCustomers", response_model=getCustomer, status_code=201)
async def create(customer: Customer):
    return create_customer(customer)


@app.get("/getAllCustomers", response_model=list[getCustomer], status_code=200)
async def get_all():
    return get_all_customers()


@app.get("/getCustomer/{customer_id}", response_model=getCustomer, status_code=200)
async def get(customer_id: str):
    return get_customer(customer_id)


@app.put("/updateCustomer/{customer_id}", response_model=getCustomer, status_code=2011)
async def update(customer_id: str, customer: Customer):
    return update_customer(customer_id, customer)


@app.delete("/deleteCustomer/{customer_id}", status_code=200)
async def delete(customer_id: str):
    return delete_customer(customer_id)


# --------------------------- Product endpoints---------------------------
@app.post("/createProducts", response_model=getProduct, status_code=201)
async def createProduct(product: Product):
    return create_product(product)


@app.get("/getProducts/", response_model=list[getProduct], status_code=200)
async def getAllProducts(skip: int | None = None, limit: int | None = None):
    return get_all_products(skip=skip, limit=limit)


@app.get("/getProduct/{product_id}", response_model=getProduct, status_code=200)
async def getProducts(product_id: str):
    return get_product(product_id)


@app.put("/updateProduct/{product_id}", response_model=getProduct, status_code=201)
async def updateProduct(product_id: str, product: Product):
    return update_product(product_id, product)


@app.delete("/deleteProduct/{product_id}", status_code=200)
async def deleteProduct(product_id: str):
    return delete_product(product_id)
