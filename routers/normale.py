from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Vehicle, VehicleLocation
from schemas import KameraRequest

router = APIRouter()

@router.post("/kamera/normale")
def kamera_normale(data: KameraRequest, db: Session = Depends(get_db)):
    vehicle = db.query(Vehicle).filter(Vehicle.targa == data.targa).first()

    if vehicle:
        last_location = (
            db.query(VehicleLocation)
            .filter(VehicleLocation.targa == data.targa)
            .order_by(VehicleLocation.created_at.desc())
            .first()
        )
        if last_location:
            last_location.lokacioni = data.lokacioni
            last_location.camera_id = data.camera_id
            db.commit()
            return {"status": "ok", "aksion": "lokacioni_updatuar", "targa": data.targa}
        else:
            new_location = VehicleLocation(
                targa=data.targa,
                camera_id=data.camera_id,
                camera_type="normale",
                lokacioni=data.lokacioni
            )
            db.add(new_location)
            db.commit()
            return {"status": "ok", "aksion": "lokacioni_shtuar", "targa": data.targa}
    else:
        new_vehicle = Vehicle(targa=data.targa)
        db.add(new_vehicle)
        db.flush()

        new_location = VehicleLocation(
            targa=data.targa,
            camera_id=data.camera_id,
            camera_type="normale",
            lokacioni=data.lokacioni
        )
        db.add(new_location)
        db.commit()
        return {"status": "ok", "aksion": "makina_regjistruar_dhe_lokacioni_shtuar", "targa": data.targa}