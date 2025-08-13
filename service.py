from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_employees(db: Session):

    query = db.query(models.Employees)

    employees_all = query.all()
    employees_all = (
        [new_data.to_dict() for new_data in employees_all]
        if employees_all
        else employees_all
    )
    res = {
        "employees_all": employees_all,
    }
    return res


async def get_employees_employee_id(db: Session, employee_id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))

    employees_one = query.first()

    employees_one = (
        (
            employees_one.to_dict()
            if hasattr(employees_one, "to_dict")
            else vars(employees_one)
        )
        if employees_one
        else employees_one
    )

    res = {
        "employees_one": employees_one,
    }
    return res


async def post_employees(db: Session, raw_data: schemas.PostEmployees):
    name: str = raw_data.name
    role: str = raw_data.role
    details: str = raw_data.details

    record_to_be_added = {"name": name, "role": role, "details": details}
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    res = {
        "employees_inserted_record": employees_inserted_record,
    }
    return res


async def put_employees_employee_id(
    db: Session, raw_data: schemas.PutEmployeesEmployeeId
):
    employee_id: int = raw_data.employee_id
    name: str = raw_data.name
    role: str = raw_data.role
    details: str = raw_data.details

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))
    employees_edited_record = query.first()

    if employees_edited_record:
        for key, value in {
            "name": name,
            "role": role,
            "details": details,
            "employee_id": employee_id,
        }.items():
            setattr(employees_edited_record, key, value)

        db.commit()
        db.refresh(employees_edited_record)

        employees_edited_record = (
            employees_edited_record.to_dict()
            if hasattr(employees_edited_record, "to_dict")
            else vars(employees_edited_record)
        )
    res = {
        "employees_edited_record": employees_edited_record,
    }
    return res


async def get_products(db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )
    res = {
        "products_all": products_all,
    }
    return res


async def get_customers(db: Session):

    query = db.query(models.Customers)

    customers_all = query.all()
    customers_all = (
        [new_data.to_dict() for new_data in customers_all]
        if customers_all
        else customers_all
    )
    res = {
        "customers_all": customers_all,
    }
    return res


async def get_customers_customer_id(db: Session, customer_id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))

    customers_one = query.first()

    customers_one = (
        (
            customers_one.to_dict()
            if hasattr(customers_one, "to_dict")
            else vars(customers_one)
        )
        if customers_one
        else customers_one
    )

    res = {
        "customers_one": customers_one,
    }
    return res


async def post_customers(db: Session, raw_data: schemas.PostCustomers):
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info
    address: str = raw_data.address

    record_to_be_added = {
        "name": name,
        "address": address,
        "contact_info": contact_info,
    }
    new_customers = models.Customers(**record_to_be_added)
    db.add(new_customers)
    db.commit()
    db.refresh(new_customers)
    customers_inserted_record = new_customers.to_dict()

    res = {
        "customers_inserted_record": customers_inserted_record,
    }
    return res


async def put_customers_customer_id(
    db: Session, raw_data: schemas.PutCustomersCustomerId
):
    customer_id: int = raw_data.customer_id
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info
    address: str = raw_data.address

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))
    customers_edited_record = query.first()

    if customers_edited_record:
        for key, value in {
            "name": name,
            "address": address,
            "customer_id": customer_id,
            "contact_info": contact_info,
        }.items():
            setattr(customers_edited_record, key, value)

        db.commit()
        db.refresh(customers_edited_record)

        customers_edited_record = (
            customers_edited_record.to_dict()
            if hasattr(customers_edited_record, "to_dict")
            else vars(customers_edited_record)
        )
    res = {
        "customers_edited_record": customers_edited_record,
    }
    return res


async def delete_customers_customer_id(db: Session, customer_id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customers_deleted = record_to_delete.to_dict()
    else:
        customers_deleted = record_to_delete
    res = {
        "customers_deleted": customers_deleted,
    }
    return res


async def get_opportunity_products(db: Session):

    query = db.query(models.OpportunityProducts)

    opportunity_products_all = query.all()
    opportunity_products_all = (
        [new_data.to_dict() for new_data in opportunity_products_all]
        if opportunity_products_all
        else opportunity_products_all
    )
    res = {
        "opportunity_products_all": opportunity_products_all,
    }
    return res


async def get_opportunity_products_opportunity_product_id(
    db: Session, opportunity_product_id: int
):

    query = db.query(models.OpportunityProducts)
    query = query.filter(
        and_(
            models.OpportunityProducts.opportunity_product_id == opportunity_product_id
        )
    )

    opportunity_products_one = query.first()

    opportunity_products_one = (
        (
            opportunity_products_one.to_dict()
            if hasattr(opportunity_products_one, "to_dict")
            else vars(opportunity_products_one)
        )
        if opportunity_products_one
        else opportunity_products_one
    )

    res = {
        "opportunity_products_one": opportunity_products_one,
    }
    return res


async def delete_employees_employee_id(db: Session, employee_id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        employees_deleted = record_to_delete.to_dict()
    else:
        employees_deleted = record_to_delete
    res = {
        "employees_deleted": employees_deleted,
    }
    return res


async def get_interactions(db: Session):

    query = db.query(models.Interactions)

    interactions_all = query.all()
    interactions_all = (
        [new_data.to_dict() for new_data in interactions_all]
        if interactions_all
        else interactions_all
    )
    res = {
        "interactions_all": interactions_all,
    }
    return res


async def get_interactions_interaction_id(db: Session, interaction_id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))

    interactions_one = query.first()

    interactions_one = (
        (
            interactions_one.to_dict()
            if hasattr(interactions_one, "to_dict")
            else vars(interactions_one)
        )
        if interactions_one
        else interactions_one
    )

    res = {
        "interactions_one": interactions_one,
    }
    return res


async def post_interactions(db: Session, raw_data: schemas.PostInteractions):
    customer_id: int = raw_data.customer_id
    employee_id: int = raw_data.employee_id
    interaction_date: datetime.date = raw_data.interaction_date
    interaction_time: str = raw_data.interaction_time
    summary: str = raw_data.summary

    record_to_be_added = {
        "summary": summary,
        "customer_id": customer_id,
        "employee_id": employee_id,
        "interaction_date": interaction_date,
        "interaction_time": interaction_time,
    }
    new_interactions = models.Interactions(**record_to_be_added)
    db.add(new_interactions)
    db.commit()
    db.refresh(new_interactions)
    interactions_inserted_record = new_interactions.to_dict()

    res = {
        "interactions_inserted_record": interactions_inserted_record,
    }
    return res


async def put_interactions_interaction_id(
    db: Session, raw_data: schemas.PutInteractionsInteractionId
):
    interaction_id: int = raw_data.interaction_id
    customer_id: int = raw_data.customer_id
    employee_id: int = raw_data.employee_id
    interaction_date: datetime.date = raw_data.interaction_date
    interaction_time: str = raw_data.interaction_time
    summary: str = raw_data.summary

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))
    interactions_edited_record = query.first()

    if interactions_edited_record:
        for key, value in {
            "summary": summary,
            "customer_id": customer_id,
            "employee_id": employee_id,
            "interaction_id": interaction_id,
            "interaction_date": interaction_date,
            "interaction_time": interaction_time,
        }.items():
            setattr(interactions_edited_record, key, value)

        db.commit()
        db.refresh(interactions_edited_record)

        interactions_edited_record = (
            interactions_edited_record.to_dict()
            if hasattr(interactions_edited_record, "to_dict")
            else vars(interactions_edited_record)
        )
    res = {
        "interactions_edited_record": interactions_edited_record,
    }
    return res


async def delete_interactions_interaction_id(db: Session, interaction_id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interactions_deleted = record_to_delete.to_dict()
    else:
        interactions_deleted = record_to_delete
    res = {
        "interactions_deleted": interactions_deleted,
    }
    return res


async def get_opportunities(db: Session):

    query = db.query(models.Opportunities)

    opportunities_all = query.all()
    opportunities_all = (
        [new_data.to_dict() for new_data in opportunities_all]
        if opportunities_all
        else opportunities_all
    )
    res = {
        "opportunities_all": opportunities_all,
    }
    return res


async def get_opportunities_opportunity_id(db: Session, opportunity_id: int):

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.opportunity_id == opportunity_id))

    opportunities_one = query.first()

    opportunities_one = (
        (
            opportunities_one.to_dict()
            if hasattr(opportunities_one, "to_dict")
            else vars(opportunities_one)
        )
        if opportunities_one
        else opportunities_one
    )

    res = {
        "opportunities_one": opportunities_one,
    }
    return res


async def post_opportunities(db: Session, raw_data: schemas.PostOpportunities):
    customer_id: int = raw_data.customer_id
    employee_id: int = raw_data.employee_id
    description: str = raw_data.description
    stage: str = raw_data.stage
    estimated_value: float = raw_data.estimated_value

    record_to_be_added = {
        "stage": stage,
        "customer_id": customer_id,
        "description": description,
        "employee_id": employee_id,
        "estimated_value": estimated_value,
    }
    new_opportunities = models.Opportunities(**record_to_be_added)
    db.add(new_opportunities)
    db.commit()
    db.refresh(new_opportunities)
    opportunities_inserted_record = new_opportunities.to_dict()

    res = {
        "opportunities_inserted_record": opportunities_inserted_record,
    }
    return res


async def put_opportunities_opportunity_id(
    db: Session, raw_data: schemas.PutOpportunitiesOpportunityId
):
    opportunity_id: int = raw_data.opportunity_id
    customer_id: int = raw_data.customer_id
    employee_id: int = raw_data.employee_id
    description: str = raw_data.description
    stage: str = raw_data.stage
    estimated_value: float = raw_data.estimated_value

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.opportunity_id == opportunity_id))
    opportunities_edited_record = query.first()

    if opportunities_edited_record:
        for key, value in {
            "stage": stage,
            "customer_id": customer_id,
            "description": description,
            "employee_id": employee_id,
            "opportunity_id": opportunity_id,
            "estimated_value": estimated_value,
        }.items():
            setattr(opportunities_edited_record, key, value)

        db.commit()
        db.refresh(opportunities_edited_record)

        opportunities_edited_record = (
            opportunities_edited_record.to_dict()
            if hasattr(opportunities_edited_record, "to_dict")
            else vars(opportunities_edited_record)
        )
    res = {
        "opportunities_edited_record": opportunities_edited_record,
    }
    return res


async def delete_opportunities_opportunity_id(db: Session, opportunity_id: int):

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.opportunity_id == opportunity_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        opportunities_deleted = record_to_delete.to_dict()
    else:
        opportunities_deleted = record_to_delete
    res = {
        "opportunities_deleted": opportunities_deleted,
    }
    return res


async def get_products_product_id(db: Session, product_id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "products_one": products_one,
    }
    return res


async def post_products(db: Session, raw_data: schemas.PostProducts):
    name: str = raw_data.name
    description: str = raw_data.description
    price: float = raw_data.price

    record_to_be_added = {"name": name, "price": price, "description": description}
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "products_inserted_record": products_inserted_record,
    }
    return res


async def put_products_product_id(db: Session, raw_data: schemas.PutProductsProductId):
    product_id: int = raw_data.product_id
    name: str = raw_data.name
    description: str = raw_data.description
    price: float = raw_data.price

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "name": name,
            "price": price,
            "product_id": product_id,
            "description": description,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()
        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )
    res = {
        "products_edited_record": products_edited_record,
    }
    return res


async def delete_products_product_id(db: Session, product_id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete
    res = {
        "products_deleted": products_deleted,
    }
    return res


async def post_opportunity_products(
    db: Session, raw_data: schemas.PostOpportunityProducts
):
    opportunity_id: int = raw_data.opportunity_id
    product_id: int = raw_data.product_id

    record_to_be_added = {"product_id": product_id, "opportunity_id": opportunity_id}
    new_opportunity_products = models.OpportunityProducts(**record_to_be_added)
    db.add(new_opportunity_products)
    db.commit()
    db.refresh(new_opportunity_products)
    opportunity_products_inserted_record = new_opportunity_products.to_dict()

    res = {
        "opportunity_products_inserted_record": opportunity_products_inserted_record,
    }
    return res


async def put_opportunity_products_opportunity_product_id(
    db: Session, raw_data: schemas.PutOpportunityProductsOpportunityProductId
):
    opportunity_product_id: int = raw_data.opportunity_product_id
    opportunity_id: int = raw_data.opportunity_id
    product_id: int = raw_data.product_id

    query = db.query(models.OpportunityProducts)
    query = query.filter(
        and_(
            models.OpportunityProducts.opportunity_product_id == opportunity_product_id
        )
    )
    opportunity_products_edited_record = query.first()

    if opportunity_products_edited_record:
        for key, value in {
            "product_id": product_id,
            "opportunity_id": opportunity_id,
            "opportunity_product_id": opportunity_product_id,
        }.items():
            setattr(opportunity_products_edited_record, key, value)

        db.commit()
        db.refresh(opportunity_products_edited_record)

        opportunity_products_edited_record = (
            opportunity_products_edited_record.to_dict()
            if hasattr(opportunity_products_edited_record, "to_dict")
            else vars(opportunity_products_edited_record)
        )
    res = {
        "opportunity_products_edited_record": opportunity_products_edited_record,
    }
    return res


async def delete_opportunity_products_opportunity_product_id(
    db: Session, opportunity_product_id: int
):

    query = db.query(models.OpportunityProducts)
    query = query.filter(
        and_(
            models.OpportunityProducts.opportunity_product_id == opportunity_product_id
        )
    )

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        opportunity_products_deleted = record_to_delete.to_dict()
    else:
        opportunity_products_deleted = record_to_delete
    res = {
        "opportunity_products_deleted": opportunity_products_deleted,
    }
    return res
