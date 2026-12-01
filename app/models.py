from datetime import datetime, timezone
from enum import Enum

from .extensions import db


class EventType(Enum):
    OCCUPIED = "occupied"
    FREED = "freed"


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class ParkingLot(db.Model):
    # TODO: Add an integer primary-key id column.
    parking_lot_id = db.Column(db.Integer, primary_key=True)
    # TODO: Add a required name column (see db.Column and nullable=False).
    parking_lot_name = db.Column(db.String, nullable=False)
    # TODO: Add an optional address column.
    parking_lot_address = db.Column(db.String)
    # TODO: Add a relationship to Spot (see db.relationship).
    spots = db.relationship("Spot", back_populates="lot")


class Spot(db.Model):
    # TODO: Add an integer primary-key id column.
    parking_spot_id = db.Column(db.Integer, primary_key=True)
    # TODO: Add lot_id as a foreign key to ParkingLot.
    parking_lot_id = db.Column(
        db.Integer, db.ForeignKey("parking_lot.parking_lot_id"), nullable=False
    )
    # TODO: Add a label column, such as "A12".
    spot_label = db.Column(db.String, nullable=False)
    # TODO: Add is_occupied as a boolean column with a False default.
    is_occupied = db.Column(db.Boolean, default=False, nullable=False)
    __table_args__ = (
        db.UniqueConstraint("parking_lot_id", "spot_label", name="uq_spot_lot_label"),
    )
    # TODO: Add relationships to ParkingLot and SpotEvent.
    lot = db.relationship("ParkingLot", back_populates="spots")
    events = db.relationship("SpotEvent", back_populates="spot")


class SpotEvent(db.Model):
    # TODO: Add an integer primary-key id column.
    spot_event_id = db.Column(db.Integer, primary_key=True)
    # TODO: Add a unique string event_id to prevent duplicate processing.
    event_id = db.Column(db.String, nullable=False)
    # TODO: Add spot_id as a foreign key to Spot.
    spot_id = db.Column(
        db.Integer, db.ForeignKey("spot.parking_spot_id"), nullable=False
    )
    # TODO: Add a device_id column.
    device_id = db.Column(db.String, nullable=False)
    # TODO: Add event_type using EventType (see db.Enum).
    event_type = db.Column(db.Enum(EventType, name="event_type_name"), nullable=False)
    # TODO: Add occurred_at for when the sensor saw the event.
    occurred_at = db.Column(db.DateTime(timezone=True), nullable=False)
    #       Use a timezone-aware datetime.
    # TODO: Add received_at for when the server received the event;
    received_at = db.Column(db.DateTime(timezone=True), nullable=False, default=utc_now)
    #       default it to utc_now.
    # TODO: Add an index across (spot_id, occurred_at).
    #       Look up db.Index.
    __table_args__ = (
        db.Index("ix_spot_event_spot_occurred", "spot_id", "occurred_at"),
        db.UniqueConstraint("event_id", name="uq_spot_event_event_id"),
    )
    spot = db.relationship("Spot", back_populates="events")
