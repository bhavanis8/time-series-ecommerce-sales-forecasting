from pydantic import BaseModel, Field


class ForecastRequest(BaseModel):
    """
    Request schema for sales forecasting.
    """

    lag_1: float = Field(
        ...,
        description="Sales from the previous day",
    )

    lag_7: float = Field(
        ...,
        description="Sales from seven days ago",
    )

    rolling_mean_7: float = Field(
        ...,
        description="7-day rolling mean of sales",
    )

    rolling_std_7: float = Field(
        ...,
        description="7-day rolling standard deviation of sales",
    )

    month: int = Field(
        ...,
        ge=1,
        le=12,
        description="Month (1-12)",
    )

    day: int = Field(
        ...,
        ge=1,
        le=31,
        description="Day of month (1-31)",
    )

    weekday: int = Field(
        ...,
        ge=0,
        le=6,
        description="Weekday (0=Monday, 6=Sunday)",
    )


class ForecastResponse(BaseModel):
    """
    Response schema for forecast prediction.
    """

    model: str = Field(
        ...,
        description="Forecasting model used",
    )

    predicted_sales: float = Field(
        ...,
        description="Predicted sales value",
    )