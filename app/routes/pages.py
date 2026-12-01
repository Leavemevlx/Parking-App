from flask import Blueprint


bp = Blueprint("pages", __name__)


@bp.get("/")
def index():
    # TODO: Fetch lots ordered by occupied spots and render the dashboard.
    pass


@bp.post("/take_spot/<int:lot_id>")
def take_spot(lot_id):
    # TODO: Call the service; return 404 for an unknown lot; redirect home.
    pass


@bp.post("/free_spot/<int:lot_id>")
def free_spot(lot_id):
    # TODO: Call the service; return 404 for an unknown lot; redirect home.
    pass


@bp.get("/lot/<int:lot_id>")
def lot(lot_id):
    # TODO: Find the lot or return 404, then render its detail page.
    pass