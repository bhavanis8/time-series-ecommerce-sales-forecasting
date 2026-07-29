from ml.recommendation.inference import (
    get_recommendations,
)


def generate_recommendations(
    product_name: str,
    top_n: int,
):
    """
    Generate product recommendations using the trained
    recommendation engine.
    """

    return get_recommendations(
        product_name=product_name,
        top_n=top_n,
    )