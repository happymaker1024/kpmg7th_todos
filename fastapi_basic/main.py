# from typing import Union
from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl
import uvicorn

app = FastAPI()

# 사용자 정보를 넘겨 받기 위한 객체 정의(class)
# DTO(Data Transfer Object)
class User(BaseModel):
    name: str
    password: str
    avatar_usr: Optional[HttpUrl] = None

# 요청 데이터 모델
@app.post("/user_info")
def creatUser(user: User):
    # 비즈니스 로직(사용자 정보를 DB저장하기)
    return user

# 응답 데이터 모델
@app.get("/user_info/me", response_model=User)
# def getUser(user: User):
#     return user
def get_user():
    # DB에서 조회
    name = "khkim"
    password = "1234"
    avatar_usr = "http://avatar.com"

    return User(name=name, password=password, avatar_usr=avatar_usr)


# 사용자가 브라우저에서 아래의 url로 요청을 하면 처리하라
# http://127.0.0.1:8000/
@app.get("/")
# 코드 들어가면 안됨
def hello():
    # 비즈니스 로직 처리
    return "hello. fastaip"

# 경로 매개변수
# http://127.0.0.1:8000/users/1
# http://127.0.0.1:8000/users/2
# http://127.0.0.1:8000/users/aaa
# http://127.0.0.1:8000/users/1234
@app.get("/users/{user_id}")
def get_user(user_id: int):
    # 비즈니스 로직 처리
    num = 20
    return {"user_id ": user_id, "num" : num}

# 쿼리 매개변수 
# http://127.0.0.1:8000/users?search=사과
@app.get("/users")
def get_users(search: str):

    # 비즈니스 로직처리 
    data = 5
    return {"search": search, "갯수": data}

# CLI 명령  uvicorn main:app --reload
# python main.py 실행하기
if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)