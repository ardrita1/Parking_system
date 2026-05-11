from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Vehicle, VehicleLocation
from schemas import KameraRequest

router = APIRouter()

@router.post("/kamera/trau-dales")
def trau_dales(data: KameraRequest, db: Session = Depends(get_db)):
    vehicle = db.query(Vehicle).filter(Vehicle.targa == data.targa).first()

    if vehicle:
        db.query(VehicleLocation).filter(VehicleLocation.targa == data.targa).delete()
        db.delete(vehicle)
        db.commit()
        return {"status": "ok", "aksion": "makina_larguar_plotesisht", "targa": data.targa}
    else:
        last_location = (
            db.query(VehicleLocation)
            .filter(VehicleLocation.targa == data.targa)
            .order_by(VehicleLocation.created_at.desc())
            .first()
        )
        if last_location:
            db.delete(last_location)
            db.commit()
            return {"status": "ok", "aksion": "lokacioni_i_fundit_fshire", "targa": data.targa}

        return {"status": "ok", "aksion": "asgje_nuk_u_gjet", "targa": data.targa}