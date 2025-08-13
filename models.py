from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Customers(Base):
    __tablename__ = 'customers'
    customer_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    contact_info = Column(String, primary_key=False )
    address = Column(String, primary_key=False )


class Employees(Base):
    __tablename__ = 'employees'
    employee_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    details = Column(String, primary_key=False )


class Interactions(Base):
    __tablename__ = 'interactions'
    interaction_id = Column(Integer, primary_key=True, autoincrement=True )
    customer_id = Column(Integer, primary_key=False )
    employee_id = Column(Integer, primary_key=False )
    interaction_date = Column(Date, primary_key=False )
    interaction_time = Column(String, primary_key=False )
    summary = Column(String, primary_key=False )


class Opportunities(Base):
    __tablename__ = 'opportunities'
    opportunity_id = Column(Integer, primary_key=True, autoincrement=True )
    customer_id = Column(Integer, primary_key=False )
    employee_id = Column(Integer, primary_key=False )
    description = Column(String, primary_key=False )
    stage = Column(String, primary_key=False )
    estimated_value = Column(Float, primary_key=False )


class Products(Base):
    __tablename__ = 'products'
    product_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    price = Column(Float, primary_key=False )


class OpportunityProducts(Base):
    __tablename__ = 'opportunity_products'
    opportunity_product_id = Column(Integer, primary_key=True, autoincrement=True )
    opportunity_id = Column(Integer, primary_key=False )
    product_id = Column(Integer, primary_key=False )


