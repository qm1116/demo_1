"""种子数据脚本 — 运行一次即可插入示例花束数据"""
from database import SessionLocal, engine
import models

models.Base.metadata.create_all(bind=engine)

FLOWERS = [
    {
        "name": "红玫瑰",
        "description": "经典热烈的爱情象征，11朵红玫瑰搭配满天星",
        "price": 128.0,
        "image_url": "https://images.unsplash.com/photo-1490750967868-88aa4f44baee?w=400&q=80",
        "meaning": "热恋、我爱你",
        "category": "爱情",
        "suitable_scene": "表白、纪念日、情人节",
    },
    {
        "name": "粉雪山玫瑰",
        "description": "温柔淡雅的粉色玫瑰，如初恋般清新",
        "price": 158.0,
        "image_url": "https://images.unsplash.com/photo-1455659817273-f96807779a8a?w=400&q=80",
        "meaning": "初恋、感动、爱的宣言",
        "category": "爱情",
        "suitable_scene": "初次约会、告白、生日",
    },
    {
        "name": "向日葵与洋桔梗",
        "description": "阳光向日葵搭配清新洋桔梗，充满活力",
        "price": 168.0,
        "image_url": "https://images.unsplash.com/photo-1551731409-43eb3e517a1a?w=400&q=80",
        "meaning": "积极向上、前程似锦",
        "category": "友情",
        "suitable_scene": "升职、毕业、开业、祝贺",
    },
    {
        "name": "白色郁金香",
        "description": "简约高雅的白色郁金香，气质出众",
        "price": 158.0,
        "image_url": "https://images.unsplash.com/photo-1520763185298-1b434c919102?w=400&q=80",
        "meaning": "纯洁、高雅、祝福",
        "category": "慰问",
        "suitable_scene": "探望长辈、祝福、感谢师长",
    },
    {
        "name": "康乃馨花束",
        "description": "粉色与红色康乃馨搭配，温馨感人",
        "price": 138.0,
        "image_url": "https://images.unsplash.com/photo-1587573089734-09cb69c0f2b4?w=400&q=80",
        "meaning": "母爱、感恩、温馨",
        "category": "亲情",
        "suitable_scene": "母亲节、生日、感恩",
    },
    {
        "name": "百合花束",
        "description": "纯白百合，香气淡雅，寓意百年好合",
        "price": 188.0,
        "image_url": "https://images.unsplash.com/photo-1563241527-3004b7be0ffd?w=400&q=80",
        "meaning": "百年好合、纯洁、祝福",
        "category": "祝福",
        "suitable_scene": "婚礼、新婚祝福、乔迁",
    },
    {
        "name": "紫色勿忘我",
        "description": "小巧精致的紫色花束，代表永恒的记忆",
        "price": 98.0,
        "image_url": "https://images.unsplash.com/photo-1468327768560-75b778cbb551?w=400&q=80",
        "meaning": "永恒的爱、不要忘记我",
        "category": "爱情",
        "suitable_scene": "异地恋、离别、思念",
    },
    {
        "name": "混色绣球花",
        "description": "大朵绣球花，色彩缤纷，团团圆圆",
        "price": 198.0,
        "image_url": "https://images.unsplash.com/photo-1487530811176-3780de880c2d?w=400&q=80",
        "meaning": "团聚、美满、希望",
        "category": "祝福",
        "suitable_scene": "家庭聚会、节日、乔迁",
    },
    {
        "name": "黄玫瑰花束",
        "description": "明亮的黄玫瑰，适合道歉或祝福友情",
        "price": 118.0,
        "image_url": "https://images.unsplash.com/photo-1455659817273-f96807779a8a?w=400&q=80",
        "meaning": "道歉、祝福、友谊",
        "category": "道歉",
        "suitable_scene": "道歉、和好、友情祝福",
    },
    {
        "name": "薰衣草花束",
        "description": "浪漫紫色薰衣草，安静而治愈",
        "price": 148.0,
        "image_url": "https://images.unsplash.com/photo-1468327768560-75b778cbb551?w=400&q=80",
        "meaning": "等待爱情、浪漫、治愈",
        "category": "爱情",
        "suitable_scene": "约会、求婚、浪漫场合",
    },
    {
        "name": "扶郎花（非洲菊）",
        "description": "色彩鲜艳的非洲菊，活力四射",
        "price": 88.0,
        "image_url": "https://images.unsplash.com/photo-1551731409-43eb3e517a1a?w=400&q=80",
        "meaning": "热情、活力、坚韧",
        "category": "友情",
        "suitable_scene": "鼓励、康复祝福、开业",
    },
    {
        "name": "白玫瑰与尤加利",
        "description": "清新白玫瑰搭配尤加利叶，简约高级",
        "price": 178.0,
        "image_url": "https://images.unsplash.com/photo-1490750967868-88aa4f44baee?w=400&q=80",
        "meaning": "纯真、高贵、尊敬",
        "category": "慰问",
        "suitable_scene": "探望、纪念、尊敬长辈",
    },
]


def seed():
    db = SessionLocal()
    try:
        existing = db.query(models.Flower).count()
        if existing > 0:
            print(f"数据库中已有 {existing} 条花束数据，跳过种子插入。")
            return
        for data in FLOWERS:
            db.add(models.Flower(**data))
        db.commit()
        print(f"成功插入 {len(FLOWERS)} 条花束数据！")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
