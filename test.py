from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

flights: list[dict] = [
    {
        "Number": 734,
        "Host": "John Doe",
        "Airport": "Rovaniemi",
        "DepartureTimeDate": "14:40",
        "BagDropAvalible": "True",
        "Aircraft": "A320"
    }
]

@app.get("/get_message")
async def get_message():
    return {"message": "Hello, World!"}

@app.get("/api/flightinfo")
async def get_flight():
    return flights


