from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/employees/')
async def get_employees(db: Session = Depends(get_db)):
    try:
        return await service.get_employees(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/employees/employee_id')
async def get_employees_employee_id(employee_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_employees_employee_id(db, employee_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/employees/')
async def post_employees(raw_data: schemas.PostEmployees, db: Session = Depends(get_db)):
    try:
        return await service.post_employees(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/employees/employee_id/')
async def put_employees_employee_id(raw_data: schemas.PutEmployeesEmployeeId, db: Session = Depends(get_db)):
    try:
        return await service.put_employees_employee_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/products/')
async def get_products(db: Session = Depends(get_db)):
    try:
        return await service.get_products(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customers/')
async def get_customers(db: Session = Depends(get_db)):
    try:
        return await service.get_customers(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customers/customer_id')
async def get_customers_customer_id(customer_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customers_customer_id(db, customer_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customers/')
async def post_customers(raw_data: schemas.PostCustomers, db: Session = Depends(get_db)):
    try:
        return await service.post_customers(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customers/customer_id/')
async def put_customers_customer_id(raw_data: schemas.PutCustomersCustomerId, db: Session = Depends(get_db)):
    try:
        return await service.put_customers_customer_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customers/customer_id')
async def delete_customers_customer_id(customer_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customers_customer_id(db, customer_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/opportunity_products/')
async def get_opportunity_products(db: Session = Depends(get_db)):
    try:
        return await service.get_opportunity_products(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/opportunity_products/opportunity_product_id')
async def get_opportunity_products_opportunity_product_id(opportunity_product_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_opportunity_products_opportunity_product_id(db, opportunity_product_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/employees/employee_id')
async def delete_employees_employee_id(employee_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_employees_employee_id(db, employee_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/')
async def get_interactions(db: Session = Depends(get_db)):
    try:
        return await service.get_interactions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/interaction_id')
async def get_interactions_interaction_id(interaction_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_interactions_interaction_id(db, interaction_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/interactions/')
async def post_interactions(raw_data: schemas.PostInteractions, db: Session = Depends(get_db)):
    try:
        return await service.post_interactions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/interactions/interaction_id/')
async def put_interactions_interaction_id(raw_data: schemas.PutInteractionsInteractionId, db: Session = Depends(get_db)):
    try:
        return await service.put_interactions_interaction_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/interactions/interaction_id')
async def delete_interactions_interaction_id(interaction_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_interactions_interaction_id(db, interaction_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/opportunities/')
async def get_opportunities(db: Session = Depends(get_db)):
    try:
        return await service.get_opportunities(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/opportunities/opportunity_id')
async def get_opportunities_opportunity_id(opportunity_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_opportunities_opportunity_id(db, opportunity_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/opportunities/')
async def post_opportunities(raw_data: schemas.PostOpportunities, db: Session = Depends(get_db)):
    try:
        return await service.post_opportunities(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/opportunities/opportunity_id/')
async def put_opportunities_opportunity_id(raw_data: schemas.PutOpportunitiesOpportunityId, db: Session = Depends(get_db)):
    try:
        return await service.put_opportunities_opportunity_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/opportunities/opportunity_id')
async def delete_opportunities_opportunity_id(opportunity_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_opportunities_opportunity_id(db, opportunity_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/products/product_id')
async def get_products_product_id(product_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_products_product_id(db, product_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/products/')
async def post_products(raw_data: schemas.PostProducts, db: Session = Depends(get_db)):
    try:
        return await service.post_products(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/products/product_id/')
async def put_products_product_id(raw_data: schemas.PutProductsProductId, db: Session = Depends(get_db)):
    try:
        return await service.put_products_product_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/products/product_id')
async def delete_products_product_id(product_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_products_product_id(db, product_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/opportunity_products/')
async def post_opportunity_products(raw_data: schemas.PostOpportunityProducts, db: Session = Depends(get_db)):
    try:
        return await service.post_opportunity_products(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/opportunity_products/opportunity_product_id/')
async def put_opportunity_products_opportunity_product_id(raw_data: schemas.PutOpportunityProductsOpportunityProductId, db: Session = Depends(get_db)):
    try:
        return await service.put_opportunity_products_opportunity_product_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/opportunity_products/opportunity_product_id')
async def delete_opportunity_products_opportunity_product_id(opportunity_product_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_opportunity_products_opportunity_product_id(db, opportunity_product_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

