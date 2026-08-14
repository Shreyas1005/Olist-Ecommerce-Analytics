import pandas as pd


def clean_data(datasets):
    """
    Clean all datasets and return cleaned DataFrames.
    """

    cleaned_datasets = {}

    for name, df in datasets.items():

        # Create a copy of the DataFrame
        df = df.copy()

        # ---------------------------------------------------
        # Convert datetime columns
        # ---------------------------------------------------
        for column in df.columns:

            if "date" in column.lower() or "timestamp" in column.lower():

                df[column] = pd.to_datetime(
                    df[column],
                    errors="coerce"
                )

        # ---------------------------------------------------
        # Remove duplicate rows from geolocation dataset
        # ---------------------------------------------------
        if name == "olist_geolocation_dataset":

            df = df.drop_duplicates()

        # ---------------------------------------------------
        # Fill missing values in products dataset
        # ---------------------------------------------------
        if name == "olist_products_dataset":

            # Fill text column
            df["product_category_name"] = df["product_category_name"].fillna("Unknown")

            # Fill numeric columns with median
            numeric_columns = [
                "product_name_lenght",
                "product_description_lenght",
                "product_photos_qty",
                "product_weight_g",
                "product_length_cm",
                "product_height_cm",
                "product_width_cm"
            ]

            for column in numeric_columns:

                median_value = df[column].median()

                df[column] = df[column].fillna(median_value)

        # Store cleaned DataFrame
        cleaned_datasets[name] = df

    return cleaned_datasets