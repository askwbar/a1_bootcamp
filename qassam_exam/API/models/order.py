from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class order(Base):
    __tablename__ = "cleaned_orders"

    order_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer,nullable=False)
    product_id = Column(Integer, nullable=False)
    quantity = Column(Integer)
    price=Column(Float, nullable=False)
    status=Column(Text, nullable=False)
    created_at =Column(DateTime,nullable=False)