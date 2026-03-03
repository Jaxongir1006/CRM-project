from typing import Optional

from ninja import ModelSchema, Schema

from .models import Customer


class ErrorSchema(Schema):
    error: str


class CustomerSchema(ModelSchema):
    class Config:
        model = Customer
        model_fields = ["id", "name", "email", "phone", "status", "address"]
        from_attributes = True


class CreateCustomerSchema(Schema):
    name: str
    email: str
    phone: str
    address: str
    status: Optional[str] = "active"


class UpdateCustomerSchema(Schema):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    status: Optional[str] = None
    address: Optional[str] = None
