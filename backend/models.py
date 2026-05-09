from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text
from sqlalchemy.orm import relationship
from .database import Base

class Flower(Base):
    __tablename__ = "flowers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False) # 花名，如红玫瑰
    description = Column(Text, nullable=True)         # 详细描述
    price = Column(Float, nullable=False)             # 价格
    image_url = Column(String, nullable=True)         # 图片链接
    meaning = Column(String, nullable=True)           # 花语，如热恋

    # 关联订单
    orders = relationship("Order", back_populates="flower")

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, nullable=False)
    customer_address = Column(String, nullable=False)
    note = Column(String, nullable=True)              # 客户给 AI 的留言
    ai_suggestion = Column(Text, nullable=True)       # AI 生成的建议或祝福语
    flower_id = Column(Integer, ForeignKey("flowers.id"))

    flower = relationship("Flower", back_populates="orders")