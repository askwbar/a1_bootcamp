from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models.order as  models
import schemas.order  as schemas
from database import get_db
import numpy as np
router = APIRouter(prefix="/orders_clean", tags=["orders_clean"])



@router.get("/latest", response_model=List[schemas.order_cleanResponse])
def latest_orders(db: Session = Depends(get_db)):
    latest = db.query(models.order_clean).all()
    latest = np.array(latest)
    latest = latest[::10]
    return sorted(latest , reverse=True)



@router.get("/stats", response_model=List[schemas.order_cleanResponse])
def latest_orders(db: Session = Depends(get_db)):
    latest = db.query(models.order_clean).all()
    latest = np.array(latest)
    latest = latest[::10]
    return sorted(latest , reverse=True)
