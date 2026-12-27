from typing import Literal

from pydantic import BaseModel, Field


# This is the shape of the answer we want from Gemini.
# Literal means only these exact values are accepted.
class Classification(BaseModel):
    category: Literal["Electrical", "Mechanical", "Sensor", "Unknown"]
    priority: Literal["Low", "Medium", "High"]
    reason: str = Field(description="One short sentence explaining the choice")
