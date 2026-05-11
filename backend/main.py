import random
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="花语助手 API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ============================================================
# 本地匹配逻辑
# ============================================================

CATEGORY_REPLY = {
    "爱情": "为你找到了几款表达爱意的花束，希望能帮到你~",
    "友情": "这些花束很适合送给朋友，传递真挚的情谊~",
    "亲情": "送给家人的花束，承载着满满的爱与感恩~",
    "祝福": "美好的祝福，就让花儿来传递吧~",
    "慰问": "一束花，一份心意，愿带去温暖与关怀~",
    "道歉": "用花传递歉意，真诚是最好的和解方式~",
}

CATEGORY_BLESSING = {
    "爱情": "愿爱意常伴左右，岁岁年年~",
    "友情": "愿友谊长存，前程似锦~",
    "亲情": "愿家人健康平安，幸福美满~",
    "祝福": "愿一切美好如期而至~",
    "慰问": "愿温暖与你同在，一切安好~",
    "道歉": "愿真诚的心能被理解，重归于好~",
}


def match_flowers(user_input: str, flowers: list) -> tuple:
    """根据用户输入匹配花束，返回 (reply, matched_flowers_with_reason)"""
    user_input_lower = user_input.lower()
    keywords = [kw.strip() for kw in user_input_lower.replace("，", " ").replace(",", " ").replace("、", " ").split() if kw.strip()]

    scored = []
    for flower in flowers:
        score = 0
        searchable = " ".join(filter(None, [
            flower.name,
            flower.meaning or "",
            flower.category or "",
            flower.suitable_scene or "",
            flower.description or "",
        ])).lower()

        for kw in keywords:
            if kw in searchable:
                score += 1

        if score > 0:
            scored.append((score, flower))

    # 按匹配分数降序排列
    scored.sort(key=lambda x: -x[0])

    if scored:
        matched = scored[:3]
        main_category = matched[0][1].category or "祝福"
        reply = CATEGORY_REPLY.get(main_category, "为你找到了以下花束推荐~")
        results = []
        for _, flower in matched:
            reason = f"花语「{flower.meaning}」，适合{flower.suitable_scene}" if flower.meaning else f"适合{flower.suitable_scene or '各种场合'}"
            blessing = CATEGORY_BLESSING.get(flower.category or main_category, "愿一切美好如期而至~")
            results.append((flower, reason, blessing))
        return reply, results

    # 无匹配时随机返回 3 个
    sample = random.sample(flowers, min(3, len(flowers)))
    reply = "暂时没有找到完全匹配的花束，为你推荐以下热门款~"
    results = []
    for flower in sample:
        reason = f"花语「{flower.meaning}」，适合{flower.suitable_scene}" if flower.meaning else "精选热门花束"
        blessing = CATEGORY_BLESSING.get(flower.category or "祝福", "愿一切美好如期而至~")
        results.append((flower, reason, blessing))
    return reply, results


# ============================================================
# 花束接口
# ============================================================

@app.get("/flowers/", response_model=List[schemas.Flower])
def read_flowers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.Flower).offset(skip).limit(limit).all()


# ============================================================
# 推荐接口
# ============================================================

@app.post("/recommend", response_model=schemas.RecommendResponse)
def recommend(body: schemas.RecommendRequest, db: Session = Depends(get_db)):
    flowers = db.query(models.Flower).all()
    if not flowers:
        raise HTTPException(status_code=400, detail="花束库存为空，请先添加花束数据")

    reply, matched = match_flowers(body.user_request, flowers)

    recommendations_out = []
    for flower, reason, blessing in matched:
        recommendations_out.append(schemas.RecommendationOut(
            id=flower.id,
            flower=schemas.Flower.model_validate(flower),
            reason=reason,
            blessing=blessing,
        ))

    return schemas.RecommendResponse(reply=reply, recommendations=recommendations_out)


# ============================================================
# 订单接口
# ============================================================

@app.post("/orders/", response_model=schemas.Order)
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    db_flower = db.query(models.Flower).filter(models.Flower.id == order.flower_id).first()
    if not db_flower:
        raise HTTPException(status_code=404, detail="Flower not found")
    db_order = models.Order(**order.model_dump())
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

