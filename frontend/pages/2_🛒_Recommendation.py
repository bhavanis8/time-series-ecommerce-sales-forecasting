import pandas as pd
import streamlit as st

from utils.api import recommend


st.title("🛒 Product Recommendation")

st.write(
    """
    Enter a product name to receive recommendations based on
    customer co-purchase patterns from the UCI Online Retail dataset.
    """
)

product_name = st.text_input(
    "Product Name",
    placeholder="e.g. HAND WARMER BIRD DESIGN",
)

top_n = st.slider(
    "Number of Recommendations",
    min_value=1,
    max_value=10,
    value=5,
)

if st.button("🚀 Get Recommendations", use_container_width=True):

    if not product_name.strip():

        st.warning(
            "Please enter a product name."
        )

    else:

        try:

            response = recommend(
                {
                    "product_name": product_name.strip(),
                    "top_n": top_n,
                }
            )

            st.info(
                f"Recommendation Type: {response['recommendation_type']}"
            )

            st.write(
                f"**Requested Product:** {response['requested_product']}"
            )

            st.write(
                f"**Recommendations Found:** {response['recommendation_count']}"
            )

            recommendations = response.get(
                "recommendations",
                [],
            )

            if recommendations:

                df = pd.DataFrame(
                    recommendations
                )

                df = df.rename(
                    columns={
                        "stock_code": "Stock Code",
                        "product_name": "Product Name",
                        "co_purchase_count": "Co-purchase Count",
                    }
                )

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True,
                )

            else:

                st.warning(
                    "No recommendations found for this product."
                )

        except Exception as error:

            st.error(
                f"Failed to fetch recommendations.\n\n{error}"
            )