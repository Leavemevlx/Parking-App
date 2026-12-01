from flask import Flask
from sqlalchemy import inspect
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models import ParkingLot, Spot, SpotEvent, EventType, utc_now

flask_app = Flask(__name__)
flask_app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
db.init_app(flask_app)

with flask_app.app_context():
    db.create_all()

    # 1. Look at what was created
    insp = inspect(db.engine)
    for table in insp.get_table_names():
        print(f"\n== {table}")
        for col in insp.get_columns(table):
            print(
                "  col:",
                col["name"],
                col["type"],
                "nullable" if col["nullable"] else "required",
            )
        for fk in insp.get_foreign_keys(table):
            print("  fk :", fk["constrained_columns"], "->", fk["referred_table"])
        for uq in insp.get_unique_constraints(table):
            print("  uq :", uq["name"], uq["column_names"])
        for ix in insp.get_indexes(table):
            print("  ix :", ix["name"], ix["column_names"])

    # 2. Check that the rules actually work
    lot = ParkingLot(parking_lot_name="Test Garage")
    db.session.add(lot)
    db.session.commit()

    db.session.add(Spot(parking_lot_id=lot.parking_lot_id, spot_label="A1"))
    db.session.commit()

    try:
        db.session.add(Spot(parking_lot_id=lot.parking_lot_id, spot_label="A1"))
        db.session.commit()
        print("\nFAIL: duplicate spot label was allowed")
    except IntegrityError:
        db.session.rollback()
        print("\nOK: duplicate spot label rejected")

    spot = db.session.query(Spot).first()

    def make_event():
        return SpotEvent(
            event_id="evt-001",
            spot_id=spot.parking_spot_id,
            device_id="test",
            event_type=EventType.OCCUPIED,
            occurred_at=utc_now(),
        )

    db.session.add(make_event())
    db.session.commit()
    try:
        db.session.add(make_event())
        db.session.commit()
        print("FAIL: duplicate event_id was allowed")
    except IntegrityError:
        db.session.rollback()
        print("OK: duplicate event_id rejected")
