from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from containers import Container
from middlewares import create_middlewares
from pydantic import BaseModel
from typing import Union
from user.interface.controllers.user_controller import router as user_routers
from example.ch06_02.sync_ex import router as sync_ex_routers
from example.ch06_02.async_ex import router as async_ex_router
from note.interface.controllers.note_controller import router as note_routers
from example.ch11_01.middleware import create_sample_middlewre
from example.ch11_01.context_sample import router as context_ex_routers

# ✅ FastAPI 인스턴스는 한 번만 선언
app = FastAPI()

# ✅ DI 컨테이너 설정
container = Container()
container.wire(modules=["user.interface.controllers.user_controller"])
app.container = container

# ✅ 라우터 등록
app.include_router(user_routers)
app.include_router(sync_ex_routers)
app.include_router(async_ex_router)
app.include_router(note_routers)
app.include_router(context_ex_routers)

# ✅ 미들웨어 등록
create_sample_middlewre(app)
create_middlewares(app)

# ✅ 예외 핸들러 등록
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={"detail": str(exc)},  # ✅ 문자열로 안전하게 변환
    )

# ✅ 테스트용 엔드포인트
class Item(BaseModel):
    name: str
    price: float
    is_offer: Union[bool, None] = None

@app.get("/")
def read_root():
    return {"Hello": "World"}

# ✅ 메인 엔트리 포인트
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", reload=True)
