from fastapi import FastAPI
from pydantic import BaseModel

from typing import Optional

app = FastAPI()

class Memo(BaseModel):
    title: str
    content: str
    is_important: Optional[bool] = None

class UserSignup(BaseModel):
    username: str
    email: str
    password: str
    age: int
    marketing_agree: bool = False

class Order(BaseModel):
    product_name: str
    price: float
    quantity: int
    coupon_code: Optional[str] = None

class MemoUpdate(BaseModel):
    title: str
    content: str
    is_important: Optional[bool] = None

class Todo(BaseModel):
    task: str
    priority: int = 3
    done: bool = False

todo_db = []

# 과제 1
@app.post("/memos/")
def create_memo(memo: Memo):
    return {"memo": memo.model_dump()}

# 과제 2
@app.post("/users/signup")
def signup(user: UserSignup):
    return {
        "message": f"{user.username}님, 가입을 환영합니다!",
        "user": {
            "username": user.username,
            "email": user.email,
            "age": user.age,
            "marketing_agree": user.marketing_agree,
        },
    }

# 과제 3
@app.post("/orders/")
def create_order(order: Order):
    total_price = order.price * order.quantity

    if order.coupon_code == "WELCOME10":
        discount = total_price * 0.1
    else:
        discount = 0

    final_price = total_price - discount

    return {
        "product_name": order.product_name,
        "quantity": order.quantity,
        "total_price": total_price,
        "discount": discount,
        "final_price": final_price,
    }

# 과제 4
@app.put("/memos/{memo_id}")
def update_memo(memo_id: int, memo: MemoUpdate):
    return {
        "memo_id": memo_id,
        "updated_memo": memo.model_dump(),
    }

# 과제 5
@app.post("/todos/")
def create_todo(todo: Todo):
    todo_data = todo.model_dump()

    todo_id = len(todo_db)
    todo_db.append(todo_data)

    return {
        "todo_id": todo_id,
        "todo": todo_data,
    }

@app.get("/todos/")
def read_todos(skip: int = 0, limit: int = 10):
    return {
        "total": len(todo_db),
        "todos": todo_db[skip:skip + limit],
    }

@app.get("/todos/{todo_id}")
def read_todo(todo_id: int):
    if todo_id < 0 or todo_id >= len(todo_db):
        return {
            "error": f"{todo_id}번 할 일이 없습니다."
        }

    return {
        "todo_id": todo_id,
        "todo": todo_db[todo_id],
    }