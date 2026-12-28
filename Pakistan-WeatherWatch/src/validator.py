from datetime import date
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict, model_validator


# ---------- CHECKLIST 5: VALIDATED WITH PYDANTIC ----------
# Define the expected structure and validation rules for a weather record.
class WeatherRecord(BaseModel):

    # Reject infinity and NaN numeric values.
    model_config = ConfigDict(allow_inf_nan=False)

    # Accept only the five supported Pakistani cities.
    city: Literal[
        "Lahore",
        "Karachi",
        "Islamabad",
        "Peshawar",
        "Quetta"
    ]

    # Require a valid date.
    date: date

    # Temperature measurements must be numeric or None.
    temperature_max: float | None
    temperature_min: float | None
    temperature_mean: float | None

    # Precipitation, rainfall and wind measurements cannot be negative.
    precipitation: float | None = Field(ge=0)
    rain: float | None = Field(ge=0)
    wind_speed_max: float | None = Field(ge=0)
    wind_gusts_max: float | None = Field(ge=0)

    # Cross-field validation: minimum temperature must not exceed maximum.
    @model_validator(mode="after")
    def validate_temperature(self):

        if (
            self.temperature_min is not None
            and self.temperature_max is not None
            and self.temperature_min > self.temperature_max
        ):
            raise ValueError(
                "Minimum temperature cannot exceed maximum temperature"
            )

        return self