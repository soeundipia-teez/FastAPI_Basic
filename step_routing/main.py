from fastapi import FastAPI, Query
from typing import List, Dict

app = FastAPI()

# 기본 endpoint
@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI"}

# 경로 파라미터 /items/1    /items/2
@app.get("/items/{item_id}")
def read_item(item_id):
    return {"item_id": item_id}

@app.get("/users/{user_id}/items/{item_name}")
def read_item(user_id, item_name):
    return {"user_id": user_id, "item_name": item_name}

# 쿼리 파라미터
# @app.get("/items/")
# def read_items(skip = 0, limit = 10):
#     return {"skip": skip, "limit": limit}

# List 데이터 타입을 쿼리 매개변수로 받는 라우트 예제
# @app.get("/items/")
# def read_items(q: List[int] = Query([])):   # 빈 리스트를 기본값으로 설정
#     return {"q": q}

# Dict 데이터 타입을 요청 바디로 받는 라우트 예제
# @app.post("/create-item/")
# def create_item(item: Dict[str, int]):
#     return item

@app.get("/items/")
def read_items(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}

@app.post("/items/")
def create_item(item: dict):
    return {"item": item}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: dict):
    return {"item_id": item_id, "updated_item": item}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    return {"message": f"Item {item_id} has been deleted"}

# <복수 경로 파라미터를 사용하는 이유>
# 웹 API에서 매우 일반적인 경우, 클라이언트는 서버에 특정자원을 정확하게 요청할 수 있다.
# 서버는 이 정보를 사용하여 요청받은 자원을 정확히 찾아 응답할 수 있다.
# URL 경로의 의미를 더욱 명확학 하고, 웹 서비스의 구조를 이해하기 쉽게 설계할 수 있다.
#
# 역할: URL의 경로와 쿼리 스트링으로부터 정보를 수집
#
# 이 두가지 매개변수를 명확하게 구분하여 사용함으로써 API의 정확성과 편의성을 향상시킬 수 있었습니다.
# 개발자는 복잡한 요청도명료하게 구분하여 처리하는 APU 설계를 할 수 있습니다.