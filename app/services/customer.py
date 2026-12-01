from app.models.customer import Customer, getCustomer
from pathlib import Path
import json

DATA_FILE = Path(__file__).parent.parent.parent / "data" / "customers.json"
DATA_FILE.parent.mkdir(parents=True, exist_ok=True)


def create_customer(customer: Customer) -> Customer:
    # Logic to create a customer in the database

    if customer.id is None or customer.name is None or customer.email is None:
        raise ValueError("Customer ID, name, and email cannot be None")

    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            customers = json.load(file)
            if any(cust["email"] == customer.email for cust in customers):
                raise ValueError("Customer with the same email already exists")
            else:
                with open(DATA_FILE, "w") as file:
                    customers.append(customer.model_dump(mode="json"))
                    json.dump(customers, file, indent=4)
    else:
        with open(DATA_FILE, "w") as file:
            json.dump([customer.model_dump(mode="json")], file, indent=4)

    return {
        "message": "Customer created successfully",
        "customer": customer.model_dump(mode="json"),
    }


def get_customer(customer_id: str) -> getCustomer:
    # Logic to retrieve a customer from the database

    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            customer = json.load(file)
            for cust in customer:
                if cust["id"] == customer_id:
                    return getCustomer(**cust)
    else:
        raise ValueError("Customer not found")


def get_all_customers() -> list[getCustomer]:
    # Logic to retrieve all customers from the database

    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            customers = json.load(file)
            return [getCustomer(**cust) for cust in customers]
    else:
        return []


def update_customer(customer_id: str, customer: Customer) -> getCustomer:
    # Logic to update a customer in the database

    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            customers = json.load(file)
            for cust in customers:
                if cust["id"] == customer_id:
                    cust.update(customer.model_dump(mode="json"))
                    with open(DATA_FILE, "w") as file:
                        json.dump(customers, file, indent=4)
                    return getCustomer(**cust)
    else:
        raise ValueError("Customer not found")


def delete_customer(customer_id: str) -> dict:
    # Logic to delete a customer from the database

    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            customers = json.load(file)
            for cust in customers:
                if cust["id"] == customer_id:
                    customers.remove(cust)
                    with open(DATA_FILE, "w") as file:
                        json.dump(customers, file, indent=4)
                    return {"message": "Customer deleted successfully"}
    else:
        raise ValueError("Customer not found")
