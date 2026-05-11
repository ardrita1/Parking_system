from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Vehicle, VehicleLocation
from schemas import KameraRequest

router = APIRouter()

@router.post("/kamera/trau-hyres")
def trau_hyres(data: KameraRequest, db: Session = Depends(get_db)):
    vehicle = db.query(Vehicle).filter(Vehicle.targa == data.targa).first()

    if vehicle:
        new_location = VehicleLocation(
            targa=data.targa,
            camera_id=data.camera_id,
            camera_type="hyrje_specifike",
            lokacioni=data.lokacioni
        )
        db.add(new_location)
        db.commit()
        return {"status": "ok", "aksion": "lokacioni_vendosur", "targa": data.targa}
    else:
        deleted = db.query(VehicleLocation).filter(VehicleLocation.targa == data.targa).delete()
        db.commit()
        return {"status": "ok", "aksion": "te_dhenat_e_vjetra_fshira", "targa": data.targa}