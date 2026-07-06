from fastapi import FastAPI, Depends, HTTPException,status, Request
from database import get_db
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import Optional, Any
from datetime import datetime
from fastapi.responses import JSONResponse
from inventories_services import get_all_inventories, create_inventory_services
app = FastAPI()

class CreateInventory(BaseModel):
    id: int
    warehouse_code: str
    location: str

    model_config = ConfigDict(from_attributes=True)
@app.get("/testconnection")
def test_connection(db: Session = Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return{
            "Thanh cong"
        }
    except Exception as err:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail= str(err)
        )
class ResponseModel(BaseModel):
    status_code: int
    message: str
    data:Optional[Any] = None
    errors: Optional[Any] = None
    timestamp: str
    path: str
def success_response(status_code: int, message: str,data:Any = None, errors: Any = None, path: Any = str):
    return ResponseModel(
        status_code = status_code,
        message = message,
        data = data,
        errors = errors,
        timestamp = datetime.now().isoformat(),
        path = path
    )
def failed_response(status_code, message: str, data: Any = None, errors: Any = None, path: Any = None):
    return JSONResponse (
        status_code=status_code,
        content={
            "status_code": status_code,
            "message":message,
            "data": data,
            "errors": errors,
            "timestamp": datetime.now().isoformat(),
            "path": path
        }
    )
@app.exception_handler(HTTPException)
def http_exception_handler(request: Request, exc: HTTPException):
    return failed_response(
        status_code= exc.status_code,
        message= "Failed",
        data= None,
        errors= exc.detail,
        path= request.url.path
    )
@app.exception_handler(Exception)
def exception_handler(request: Request, exc:Exception):
    return failed_response(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        message="Failed",
        data= None,
        errors= str(exc),
        path=request.url.path
    )
@app.post("/inventories")
def create_inventory(request: Request,new_inven: CreateInventory,db: Session = Depends(get_db)):
    new_inven = create_inventory_services(
        db,
        new_inven.warehouse_code,
        new_inven.location
    )
    return success_response(
        status_code=status.HTTP_201_CREATED,
        message="Success",
        data=new_inven,
        errors= None,
        path= request.url.path
    )
@app.get("/inventories")
def get_all(request: Request,db: Session = Depends(get_db)):
    list = get_all_inventories(db)
    return success_response (
        status_code= status.HTTP_200_OK,
        message="Success!",
        data={
        "list": [
            CreateInventory.model_validate(item).model_dump()
            for item in list
        ]
    },
        errors= None,
        path= request.url.path
    )
