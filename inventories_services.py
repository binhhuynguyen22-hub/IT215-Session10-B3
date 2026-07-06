from sqlalchemy.orm import Session
from model import ClassModel
from datetime import datetime
from fastapi import HTTPException, status
def get_all_inventories(db: Session):
    list_inventories = db.query(ClassModel).all()
    return list_inventories

def create_inventory_services(db: Session, warehouse_code: str, location: str):
    
    check = db.query(ClassModel).filter(ClassModel.warehouse_code == warehouse_code).first()
    if check:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Da ton tai ma "
        )
    new_inventory = ClassModel(
        warehouse_code = warehouse_code,
        location = location
    )
    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)
    return {
        "warehouse_code": new_inventory.warehouse_code,
        "location": new_inventory.location
    }