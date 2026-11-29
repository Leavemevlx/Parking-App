# Parking-App

Parking-App is a small Flask app for viewing parking lots and updating their
current occupancy. Flask handles browser requests, Flask-SQLAlchemy reads and
writes the configured database, and Jinja templates render the pages.

## How to think about the app

Think of each interaction as **request → database → response**:

1. A browser requests a page or submits an occupancy action.
2. A Flask route reads or updates a `ParkingLot` row.
3. The route renders a template or redirects back to the dashboard.
4. The dashboard calculates open spaces as `total_spots - spots_taken`.

The database is the source of truth for the current count. The app tracks a
count per lot, not individual numbered spaces or named reservations.

## Request flow

```mermaid
flowchart TD
    Browser[Browser]
    Home{Request}
    DB[(Database configured by DATABASE_URL)]

    Browser --> Home
    Home -->|GET /| List[Load all ParkingLot rows]
    List --> Sort[Sort by spots_taken]
    Sort --> Dashboard[Render index.html]
    DB --> List
    Dashboard -->|View Details| DetailRequest[GET /lot/lot_id]
    DetailRequest --> Detail[Load one ParkingLot]
    DB --> Detail
    Detail --> LotPage[Render lot.html]
    LotPage -->|Open directions| Maps[Google Maps or Apple Maps]

    Dashboard -->|POST /take_spot/lot_id| Take[Load lot and increment spots_taken]
    Dashboard -->|POST /free_spot/lot_id| Free[Load lot; decrement if count is above zero]
    Take -->|Commit| DB
    Free -->|Commit when decremented| DB
    Take --> Redirect[Redirect to GET /]
    Free --> Redirect
    Redirect --> Browser
```

`ParkingLot` is the active data model for the dashboard and occupancy actions.
`SpotEvent` is defined in the code, but the current routes do not create event
records.

## Local setup

Install Python 3.14 and PostgreSQL 19. From the project folder, run:

    python -m venv venv
    .\venv\Scripts\python.exe -m pip install Flask==3.1.3 Flask-SQLAlchemy==3.1.1 SQLAlchemy==2.0.51 psycopg2-binary==2.9.12

On a fresh PostgreSQL install, connect as postgres in psql and run:

    CREATE ROLE parkcloud_app LOGIN;
    \password parkcloud_app
    CREATE DATABASE parkcloud_dev OWNER parkcloud_app;
    \q

In each new PowerShell terminal, set DATABASE_URL for the local app.
Enter the app password only when prompted.

    $pw = Read-Host 'Password for parkcloud_app' -AsSecureString
    $encoded = [uri]::EscapeDataString([System.Net.NetworkCredential]::new('', $pw).Password)
    $env:DATABASE_URL = "postgresql+psycopg2://parkcloud_app:${encoded}@127.0.0.1:5432/parkcloud_dev"
    Remove-Variable pw, encoded

On a new database, run:

    .\venv\Scripts\python.exe -m flask --app app shell

At the Python prompt, run:

    db.create_all()
    exit()

Start the server and open <http://127.0.0.1:5000/>:

    .\venv\Scripts\python.exe -m flask --app app run

## Current scope

- `GET /` displays lots sorted by current occupancy and shows available spots.
- `GET /lot/<lot_id>` displays one lot and links to map directions.
- `POST /take_spot/<lot_id>` increments a lot's occupied-space count.
- `POST /free_spot/<lot_id>` decrements the count when it is above zero.

Occupancy updates currently have no authorization or CSRF protection. The
routes also do not handle unknown lot IDs or prevent taking a spot when a lot
is full; these are follow-up improvements, not guarantees of the current
behavior. The app currently starts with Flask debug mode enabled, so keep it
local and disable debug mode before deployment.
