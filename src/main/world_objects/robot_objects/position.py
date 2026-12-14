from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from math import sqrt, isclose, cos, sin, isnan, isinf

from src.main.world_objects.robot_objects.degrees import Degrees


class InvalidPositionError(Exception):
    """Custom exception for invalid position coordinates."""
    pass


@dataclass(frozen=True)
class Position:
    x: float
    y: float

    def __post_init__(self):
        # Check if coordinates are numeric
        if not isinstance(self.x, (int, float)) or not isinstance(self.y, (int, float)) or isnan(self.x) or isnan(self.y) or isinf(self.x) or isinf(self.y):  #
            raise InvalidPositionError(
                f"Coordinates must be numeric, got x: {type(self.x).__name__}, y: {type(self.y).__name__}."
            )

    def move(self, angle: "Degrees" | int, steps: float) -> "Position":
        """Move the position by a certain number of steps in the specified angle."""
        if not isinstance(angle, Degrees):  #
            raise ValueError("Angle must be a Degrees instance.")

        rad_angle = angle.to_radians()
        return Position(
            self.x + steps * cos(rad_angle), self.y + steps * sin(rad_angle)
        )

    def is_in(self, top_left: "Position", bottom_right: "Position") -> bool:
        """Check if the position is within a defined rectangular area."""
        if not all(isinstance(p, Position) for p in [top_left, bottom_right]):  #
            raise ValueError("Top left and bottom right must be Position instances.")
        return (
            top_left.x <= self.x <= bottom_right.x
            and bottom_right.y <= self.y <= top_left.y
        )

    def __eq__(self, other: object) -> bool:
        """Check equality of two positions."""
        if not isinstance(other, Position):
            return NotImplemented
        return isclose(self.x, other.x, abs_tol=1e-9) and isclose(
            self.y, other.y, abs_tol=1e-9
        )
