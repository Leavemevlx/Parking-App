ef record_event(data):
    """Returns (event, created). created=False means a duplicate we ignored."""
    # TODO: check required fields (event_id, device_id, spot_id, event_type,
    #       occurred_at) -> ServiceError(..., 400)
    # TODO: convert event_type to EventType -> 400 if invalid (ValueError)
    # TODO: parse occurred_at with datetime.fromisoformat -> 400 if invalid
    # TODO: if this event_id already exists, return (existing, False)
    # TODO: select the Spot with .with_for_update() -> ServiceError(404) if None
    # TODO: set spot.is_occupied from the event type
    # TODO: add the SpotEvent in the SAME transaction, commit once
    # TODO: on IntegrityError: rollback, fetch the existing event, return (it, False)
    ...


def take_spot(spot_id, device_id="web-ui"):
    # TODO: build the data dict (uuid4 event_id, utc_now().isoformat()) -> record_event
    ...


def free_spot(spot_id, device_id="web-ui"):
    # TODO: same, with EventType.FREED
    ...


def get_lot_counts(lot_id):
    # TODO: count all spots and occupied spots for the lot -> dict
    #       (total, taken, available). 404 if the lot doesn't exist.
    ...


def list_lots_with_counts():
    # TODO: one query with func.count and group_by, joining Spot to ParkingLot
    #       (use an outer join so empty lots still appear)
    ...


def get_spots_for_lot(lot_id):
    # TODO: return the lot's spots ordered by label -> 404 if lot missing
    ...


def create_lot(name, address=None):
    ...


def add_spots(lot_id, labels):
    # TODO: bulk-add one Spot per label, commit once
    ...