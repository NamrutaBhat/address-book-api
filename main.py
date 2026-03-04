from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import logging

from . import models, schemas, utils
from .database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/addresses", response_model=schemas.AddressOut)
def create_address(address: schemas.AddressCreate, db: Session = Depends(get_db)):
    db_address = models.Address(**address.dict())
    db.add(db_address)
    db.commit()
    db.refresh(db_address)
    logger.info("Address created")
    return db_address

@app.get("/addresses", response_model=List[schemas.AddressOut])
def get_addresses(db: Session = Depends(get_db)):
    return db.query(models.Address).all()

@app.put("/addresses/{address_id}", response_model=schemas.AddressOut)
def update_address(address_id: int, address: schemas.AddressUpdate, db: Session = Depends(get_db)):
    db_address = db.query(models.Address).filter(models.Address.id == address_id).first()
    if not db_address:
        raise HTTPException(status_code=404, detail="Address not found")
    for key, value in address.dict().items():
        setattr(db_address, key, value)
    db.commit()
    db.refresh(db_address)
    logger.info("Address updated")
    return db_address

@app.delete("/addresses/{address_id}")
def delete_address(address_id: int, db: Session = Depends(get_db)):
    db_address = db.query(models.Address).filter(models.Address.id == address_id).first()
    if not db_address:
        raise HTTPException(status_code=404, detail="Address not found")
    db.delete(db_address)
    db.commit()
    logger.info("Address deleted")
    return {"detail": "Address deleted"}

@app.get("/addresses/nearby", response_model=List[schemas.AddressOut])
def nearby_addresses(lat: float, lon: float, distance: float, db: Session = Depends(get_db)):
    results = []
    addresses = db.query(models.Address).all()
    for addr in addresses:
        dist = utils.haversine(lat, lon, addr.latitude, addr.longitude)
        if dist <= distance:
            results.append(addr)
    return results
