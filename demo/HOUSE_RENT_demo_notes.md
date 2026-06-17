# HOUSE RENT Demo Notes

## Project Heading

HOUSE RENT

## Program Overview

HOUSE RENT is a MERN stack house rental application. It uses a React frontend, an Express and Node.js backend, and MongoDB for storing users, properties, and booking records.

Main project parts:

- `client/` contains the React and Vite user interface.
- `server/` contains the Express REST API.
- `server/routes/` contains routes for authentication, properties, bookings, admin, owner, and user actions.
- `server/models/` contains the database models for users, properties, and bookings.
- `server/controllers/` contains the main backend logic.

## How to Run

Start MongoDB first, then run the backend and frontend in separate terminals.

Backend:

```bash
cd server
npm install
npm run dev
```

Backend output:

```text
Server listening on http://localhost:8000
```

Frontend:

```bash
cd client
npm install
npm run dev
```

Frontend output:

```text
Local: http://localhost:5173
```

## Output Exploration

After running the project, open the frontend in the browser at `http://localhost:5173`.

Expected application flow:

- Home page displays the HouseRent landing screen.
- Users can register as a tenant or owner.
- Tenants can browse rental properties and send booking requests.
- Owners can add properties after admin approval.
- Admin users can approve owners and view/manage property data.
- Backend API can be checked at `http://localhost:8000`, which returns a HouseRent API running message.

## Demo Video Files

- `HOUSE_RENT_demo_video.avi` is the generated demo video.
- `HOUSE_RENT_demo_preview.jpg` is a preview image for the video.
- `create-house-rent-demo-video.py` is the program used to generate the video.
- `house-rent-demo-video.html` is an animated browser version of the demo.
