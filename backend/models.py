from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class Flower(Base):
    __tablename__ = "flowers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(Text, nullable=True)
    price = Column(Float, nullable=False)
    image_url = Column(String, nullable=True)
    meaning = Column(String, nullable=True)
    category = Column(String, nullable=True)
    suitable_scene = Column(String, nullable=True)

    orders = relationship("Order", back_populates="flower")


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, nullable=False)
    customer_address = Column(String, nullable=False)
    note = Column(String, nullable=True)
    flower_id = Column(Integer, ForeignKey("flowers.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

    flower = relationship("Flower", back_populates="orders")
