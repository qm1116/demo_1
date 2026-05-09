from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schemas
from database import SessionLocal, engine

# 创建数据库表
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="MiMo 智能花店 API")

# 依赖项：获取数据库会话
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- 模拟 MiMo AI 调用函数 ---
# 在申请下来 Token 后，我们将在这里替换为真实的 API 调用
def call_mimo_agent(user_input: str, flower_context: str) -> str:
    # 这里模拟 AI 返回了一段非常有文采的贺卡祝福语
    return f"🤖 [MiMo AI 模拟回复]: 根据您的要求 '{user_input}' 和花束 '{flower_context}'，为您生成专属祝福：愿这束花带给您一整天的好心情，就像春天的微风一样温柔。"

# 1. 获取所有鲜花
@app.get("/flowers/", response_model=List[schemas.Flower])
def read_flowers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    flowers = db.query(models.Flower).offset(skip).limit(limit).all()
    return flowers

# 2. 创建订单 (触发 AI)
@app.post("/orders/", response_model=schemas.Order)
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    # 1. 查找对应的鲜花信息
    db_flower = db.query(models.Flower).filter(models.Flower.id == order.flower_id).first()
    if not db_flower:
        raise HTTPException(status_code=404, detail="Flower not found")
    
    # 2. 调用 MiMo AI 生成建议/祝福语
    # 我们把用户留言和鲜花信息拼在一起发给 AI
    ai_response = call_mimo_agent(order.note or "无", db_flower.name)
    
    # 3. 创建订单对象
    db_order = models.Order(
        **order.dict(), 
        ai_suggestion=ai_response # 存入 AI 的生成结果
    )
    
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order