from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    """Validated model for space station monitoring data."""

    station_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=1, max_length=50)
    crew_size: int = Field(..., ge=1, le=20)
    power_level: float = Field(..., ge=0.0, le=100.0)
    oxygen_level: float = Field(..., ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(None, max_length=200)


def display_station(station: SpaceStation) -> None:
    """Print formatted station info to stdout."""
    status: str = (
        "Operational"
        if station.is_operational
        else "Non-Operational"
    )
    print("Valid station created:")
    print(f"  ID: {station.station_id}")
    print(f"  Name: {station.name}")
    print(f"  Crew: {station.crew_size} people")
    print(f"  Power: {station.power_level}%")
    print(f"  Oxygen: {station.oxygen_level}%")
    print(f"  Status: {status}")


def main() -> None:
    """Demonstrate SpaceStation validation with valid and invalid data."""
    print("Space Station Data Validation")
    print("=" * 40)

    station = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime.fromisoformat("2024-01-15T08:00:00"),
        is_operational=True,
        notes=None,
    )
    display_station(station)

    print("=" * 40)

    try:
        SpaceStation(
            station_id="ISS002",
            name="Overcrowded Station",
            crew_size=25,
            power_level=70.0,
            oxygen_level=88.0,
            last_maintenance=datetime.fromisoformat("2024-03-10T12:00:00"),
            is_operational=True,
            notes=None,
        )
    except ValidationError as exc:
        print("Expected validation error:")
        for error in exc.errors():
            print(f"  {error['msg']}")


if __name__ == "__main__":
    main()
