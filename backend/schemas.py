from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


# --- Flower ---
class FlowerBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    image_url: Optional[str] = None
    meaning: Optional[str] = None
    category: Optional[str] = None
    suitable_scene: Optional[str] = None


class FlowerCreate(FlowerBase):
    pass


class Flower(FlowerBase):
    id: int
    model_config = {"from_attributes": True}


# --- Recommend ---
class RecommendRequest(BaseModel):
    user_request: str


class RecommendationOut(BaseModel):
    id: int
    flower: Flower
    reason: Optional[str] = None
    blessing: Optional[str] = None
    accepted: Optional[bool] = None
    model_config = {"from_attributes": True}


class RecommendResponse(BaseModel):
    reply: str
    recommendations: List[RecommendationOut] = []


# --- Order ---
class OrderCreate(BaseModel):
    recommendation_id: Optional[int] = None
    customer_name: str
    customer_address: str
    note: Optional[str] = None
    flower_id: int


class Order(BaseModel):
    id: int
    recommendation_id: Optional[int] = None
    customer_name: str
    customer_address: str
    note: Optional[str] = None
    flower_id: int
    created_at: datetime
    model_config = {"from_attributes": True}
