from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Customers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    address: Optional[str]=None


class ReadCustomers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    address: Optional[str]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    name: Optional[str]=None
    role: Optional[str]=None
    details: Optional[str]=None


class ReadEmployees(BaseModel):
    name: Optional[str]=None
    role: Optional[str]=None
    details: Optional[str]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    interaction_date: Optional[datetime.date]=None
    interaction_time: Optional[str]=None
    summary: Optional[str]=None


class ReadInteractions(BaseModel):
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    interaction_date: Optional[datetime.date]=None
    interaction_time: Optional[str]=None
    summary: Optional[str]=None
    class Config:
        from_attributes = True


class Opportunities(BaseModel):
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    description: Optional[str]=None
    stage: Optional[str]=None
    estimated_value: Optional[float]=None


class ReadOpportunities(BaseModel):
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    description: Optional[str]=None
    stage: Optional[str]=None
    estimated_value: Optional[float]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None
    class Config:
        from_attributes = True


class OpportunityProducts(BaseModel):
    opportunity_id: Optional[int]=None
    product_id: Optional[int]=None


class ReadOpportunityProducts(BaseModel):
    opportunity_id: Optional[int]=None
    product_id: Optional[int]=None
    class Config:
        from_attributes = True




class PostEmployees(BaseModel):
    name: Optional[str]=None
    role: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesEmployeeId(BaseModel):
    employee_id: Optional[int]=None
    name: Optional[str]=None
    role: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomersCustomerId(BaseModel):
    customer_id: Optional[int]=None
    name: Optional[str]=None
    contact_info: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    interaction_date: Optional[Any]=None
    interaction_time: Optional[str]=None
    summary: Optional[str]=None

    class Config:
        from_attributes = True



class PutInteractionsInteractionId(BaseModel):
    interaction_id: Optional[int]=None
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    interaction_date: Optional[Any]=None
    interaction_time: Optional[str]=None
    summary: Optional[str]=None

    class Config:
        from_attributes = True



class PostOpportunities(BaseModel):
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    description: Optional[str]=None
    stage: Optional[str]=None
    estimated_value: Optional[Any]=None

    class Config:
        from_attributes = True



class PutOpportunitiesOpportunityId(BaseModel):
    opportunity_id: Optional[int]=None
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    description: Optional[str]=None
    stage: Optional[str]=None
    estimated_value: Optional[Any]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[Any]=None

    class Config:
        from_attributes = True



class PutProductsProductId(BaseModel):
    product_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[Any]=None

    class Config:
        from_attributes = True



class PostOpportunityProducts(BaseModel):
    opportunity_id: Optional[int]=None
    product_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutOpportunityProductsOpportunityProductId(BaseModel):
    opportunity_product_id: Optional[int]=None
    opportunity_id: Optional[int]=None
    product_id: Optional[int]=None

    class Config:
        from_attributes = True

