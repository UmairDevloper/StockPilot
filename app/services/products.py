from app.models.product import Product, getProduct
from pathlib import Path
import json


DATA_FILE = Path(__file__).parent.parent.parent / "data" / "products.json"
DATA_FILE.parent.mkdir(parents=True, exist_ok=True)


def create_product(product: Product) -> Product:
    # Logic to create a product in the database

    if (
        product.id is None
        or product.name is None
        or product.description is None
        or product.price is None
        or product.quantity is None
    ):
        raise ValueError(
            "Product ID, name, description, price, and quantity cannot be None"
        )

    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            products = json.load(file)
            if any(prod["name"] == str(product.name) for prod in products):
                raise ValueError("Product with the same name already exists")
            else:
                with open(DATA_FILE, "w") as file:
                    products.append(product.model_dump(mode="json"))
                    json.dump(products, file, indent=4)
    else:
        with open(DATA_FILE, "w") as file:
            json.dump([product.model_dump(mode="json")], file, indent=4)

    return {
        "message": "Product created successfully",
        "product": product.model_dump(mode="json"),
    }


def get_all_products() -> list[getProduct]:
    # Logic to retrieve all products from the database

    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            products = json.load(file)
            return [getProduct(**prod) for prod in products]
    else:
        return []


def get_product(product_id: str) -> getProduct:
    # Logic to retrieve a product from the database

    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            products = json.load(file)
            for prod in products:
                if prod["id"] == product_id:
                    return getProduct(**prod)
    else:
        raise ValueError("Product not found")


def update_product(product_id: str, product: Product) -> getProduct:
    # Logic to update a product in the database

    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            products = json.load(file)
            for prod in products:
                if prod["id"] == product_id:
                    prod.update(product.model_dump(mode="json"))
                    with open(DATA_FILE, "w") as file:
                        json.dump(products, file, indent=4)
                    return getProduct(**prod)
    else:
        raise ValueError("Product not found")


def delete_product(product_id: str) -> dict:
    # Logic to delete a product from the database

    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            products = json.load(file)
            for prod in products:
                if prod["id"] == product_id:
                    products.remove(prod)
                    with open(DATA_FILE, "w") as file:
                        json.dump(products, file, indent=4)
                    return {"message": "Product deleted successfully"}
    else:
        raise ValueError("Product not found")
