from pydantic import BaseModel
from typing import Optional

# 鲜花的基础模型
class FlowerBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    image_url: Optional[str] = None
    meaning: Optional[str] = None

class FlowerCreate(FlowerBase):
    pass

class Flower(FlowerBase):
    id: int
    class Config:
        orm_mode = True

# 订单的基础模型
class OrderBase(BaseModel):
    customer_name: str
    customer_address: str
    note: Optional[str] = None # 这里将作为 AI 的输入
    flower_id: int

class OrderCreate(OrderBase):
    pass

class Order(OrderBase):
    id: int
    ai_suggestion: Optional[str] = None
    flower: Flower
    
    class Config:
        orm_mode = True