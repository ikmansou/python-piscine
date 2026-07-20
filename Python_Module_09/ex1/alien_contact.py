from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, ValidationError, model_validator


class ContactType(str, Enum):
    """Possible modes of alien contact."""

    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    """Validated model for alien contact reports."""

    contact_id: str = Field(..., min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(..., min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(..., ge=0.0, le=10.0)
    duration_minutes: int = Field(..., ge=1, le=1440)
    witness_count: int = Field(..., ge=1, le=100)
    message_received: Optional[str] = Field(None, max_length=500)
    is_verified: bool = False

    @model_validator(mode="after")
    def validate_contact_rules(self) -> "AlienContact":
        """Apply cross-field business rules after per-field validation."""
        # Contact IDs must be prefixed "AC" for Alien Contact
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")

        # Physical encounters require official verification
        if (
            self.contact_type == ContactType.physical
            and not self.is_verified
        ):
            raise ValueError("Physical contact reports must be verified")

        # Telepathic reports need enough witnesses to be credible
        if (
            self.contact_type == ContactType.telepathic
            and self.witness_count < 3
        ):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )

        # A strong signal without a recorded message is suspicious
        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError(
                "Strong signals (> 7.0) should include received messages"
            )

        return self


def display_contact(report: AlienContact) -> None:
    """Print formatted contact report to stdout."""
    msg: str = (
        f"'{report.message_received}'"
        if report.message_received
        else "None"
    )
    print("Valid contact report:")
    print(f"  ID: {report.contact_id}")
    print(f"  Type: {report.contact_type.value}")
    print(f"  Location: {report.location}")
    print(f"  Signal: {report.signal_strength}/10")
    print(f"  Duration: {report.duration_minutes} minutes")
    print(f"  Witnesses: {report.witness_count}")
    print(f"  Message: {msg}")


def main() -> None:
    """Demonstrate AlienContact validation with valid and invalid reports."""
    print("Alien Contact Log Validation")
    print("=" * 40)

    # Valid radio contact with a strong signal and message
    report = AlienContact(
        contact_id="AC_2024_001",
        timestamp=datetime.fromisoformat("2024-06-15T03:27:00"),
        location="Area 51, Nevada",
        contact_type=ContactType.radio,
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli",
        is_verified=True,
    )
    display_contact(report)

    print("=" * 40)

    # Invalid: telepathic contact with only 1 witness
    try:
        AlienContact(
            contact_id="AC_2024_002",
            timestamp=datetime.fromisoformat("2024-07-01T22:00:00"),
            location="Roswell, New Mexico",
            contact_type=ContactType.telepathic,
            signal_strength=5.0,
            duration_minutes=10,
            witness_count=1,
            message_received=None,
            is_verified=False,
        )
    except ValidationError as exc:
        print("Expected validation error:")
        for error in exc.errors():
            print(f"  {error['msg']}")


if __name__ == "__main__":
    main()
