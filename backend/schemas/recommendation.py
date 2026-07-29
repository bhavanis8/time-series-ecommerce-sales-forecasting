from pydantic import BaseModel, Field


class RecommendationRequest(BaseModel):
    """
    Request schema for product recommendations.
    """

    product_name: str = Field(
        ...,
        description="Product description/name",
    )

    top_n: int = Field(
        default=5,
        ge=1,
        le=20,
        description="Number of recommendations to return",
    )


class RecommendationItem(BaseModel):
    """
    Single recommended product.
    """

    stock_code: str = Field(
        ...,
        description="Product stock code",
    )

    product_name: str = Field(
        ...,
        description="Product description",
    )

    co_purchase_count: int = Field(
        ...,
        description="Number of co-purchases",
    )


class RecommendationResponse(BaseModel):
    """
    Recommendation response.
    """

    recommendation_type: str = Field(
        ...,
        description="Recommendation strategy used",
    )

    requested_product: str = Field(
        ...,
        description="Product requested by the user",
    )

    recommendation_count: int = Field(
        ...,
        description="Total recommendations returned",
    )

    recommendations: list[RecommendationItem] = Field(
        ...,
        description="List of recommended products",
    )