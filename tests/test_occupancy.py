import unittest

from app import create_app
from app.extensions import db
from app.models import ParkingLot, SpotEvent


class OccupancyRouteTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app(
            {
                "TESTING": True,
                "SQLALCHEMY_DATABASE_URI": "sqlite://",
            }
        )
        self.context = self.app.app_context()
        self.context.push()
        db.create_all()
        lot = ParkingLot(
            name="Test Garage",
            total_spots=1,
            spots_taken=0,
            address="1 Main Street",
        )
        db.session.add(lot)
        db.session.commit()
        self.lot_id = lot.id
        self.client = self.app.test_client()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.context.pop()

    def test_take_spot_stops_at_capacity_and_records_only_a_change(self):
        self.client.post(f"/take_spot/{self.lot_id}")
        self.client.post(f"/take_spot/{self.lot_id}")

        lot = db.session.get(ParkingLot, self.lot_id)
        self.assertEqual(lot.spots_taken, 1)
        self.assertEqual(SpotEvent.query.count(), 1)

    def test_free_spot_does_not_make_count_negative(self):
        self.client.post(f"/free_spot/{self.lot_id}")

        lot = db.session.get(ParkingLot, self.lot_id)
        self.assertEqual(lot.spots_taken, 0)
        self.assertEqual(SpotEvent.query.count(), 0)

    def test_closed_lot_cannot_be_filled(self):
        lot = db.session.get(ParkingLot, self.lot_id)
        lot.status = False
        db.session.commit()

        self.client.post(f"/take_spot/{self.lot_id}")

        self.assertEqual(lot.spots_taken, 0)

    def test_unknown_lot_returns_not_found(self):
        response = self.client.post("/take_spot/999")

        self.assertEqual(response.status_code, 404)

    def test_homepage_and_lot_page_render(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        self.assertEqual(self.client.get(f"/lot/{self.lot_id}").status_code, 200)


if __name__ == "__main__":
    unittest.main()
