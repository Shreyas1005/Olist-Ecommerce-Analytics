def data_quality_report(datasets):
#     """
#     Display a data quality report for every dataset.
#     """

    print("=" * 70)
    print("DATA QUALITY REPORT")
    print("=" * 70)

#     for name, df in datasets.items():

#         print(f"\nDataset: {name}")
#         print("-" * 70)

#         print(f"Rows: {df.shape[0]}")
#         print(f"Columns: {df.shape[1]}")

#         print("\nFirst 5 Rows:")
#         print(df.head())

#         print("\nColumns:")
#         print(df.columns.tolist())

#         print("\nData Types:")
#         print(df.dtypes)

#         print("\nMissing Values:")
#         print(df.isnull().sum())

#         print(f"\nDuplicate Rows: {df.duplicated().sum()}")

#         print("=" * 70)

'''-----------------------------------------------------------------------------'''

def create_sales_dataset(datasets):
    """
    Create a master sales dataset by merging
    orders, order_items, products and customers.
    """
    
    orders = datasets["olist_orders_dataset"]

    order_items = datasets["olist_order_items_dataset"]

    products = datasets["olist_products_dataset"]

    customers = datasets["olist_customers_dataset"]
    
    
    sales = orders.merge(
        order_items,
        on = "order_id",
        how = "inner",
    )
    
    sales = sales.merge(
    products,
    on="product_id",
    how="left"
    )
    
    sales = sales.merge(
    customers,
    on="customer_id",
    how="left"
    )

    # print(sales.head())
    print(sales.shape)
    print(sales.columns.tolist())

    return sales

'''-----------------------------------------------------------------------------'''

def sales_kpis(sales):
    """
    Calculate executive sales KPIs.
    """

    total_revenue = sales["price"].sum()

    total_orders = sales["order_id"].nunique()

    average_order_value = total_revenue / total_orders

    average_items_per_order = len(sales) / total_orders

    kpis = {
        "total_revenue": total_revenue,
        "total_orders": total_orders,
        "average_order_value": average_order_value,
        "average_items_per_order": average_items_per_order
    }

    return kpis

'''-----------------------------------------------------------------------------'''

def category_analysis(sales):
    """
    Analyze sales performance by product category.
    """
    
    category_summary = (
    sales.groupby("product_category_name")
    .agg({
        "price": ["sum", "mean"],
        "order_id": "nunique",
        "product_id": "count"
    })
    )

    category_summary.columns = [
        "total_revenue",
        "average_price",
        "total_orders",
        "units_sold"
    ]

    category_summary = category_summary.reset_index()

    category_summary = category_summary.sort_values(
        by="total_revenue",
        ascending=False
    )
    return category_summary

'''-----------------------------------------------------------------------------'''

def category_insights(category_summary):
    """
    Generate business insights from category analysis.
    """

    insights = {
        "highest_revenue_category": category_summary.iloc[0]["product_category_name"],
        "highest_revenue": category_summary.iloc[0]["total_revenue"],

        "highest_units_sold_category": category_summary.sort_values(
            by="units_sold",
            ascending=False
        ).iloc[0]["product_category_name"],

        "highest_units_sold": category_summary.sort_values(
            by="units_sold",
            ascending=False
        ).iloc[0]["units_sold"],

        "highest_average_price_category": category_summary.sort_values(
            by="average_price",
            ascending=False
        ).iloc[0]["product_category_name"],

        "highest_average_price": category_summary.sort_values(
            by="average_price",
            ascending=False
        ).iloc[0]["average_price"]
    }
    return insights

'''-----------------------------------------------------------------------------'''

    
def state_analysis(sales):
    """
    Analyze revenue by customer state.
    """

    state_summary = (
        sales.groupby("customer_state")
        .agg({
            "price": "sum",
            "order_id": "nunique"
        })
    )

    state_summary.columns = [
        "total_revenue",
        "total_orders"
    ]

    state_summary = state_summary.reset_index()

    state_summary = state_summary.sort_values(
        by="total_revenue",
        ascending=False
    )

    return state_summary
    
'''-----------------------------------------------------------------------------'''
    
def monthly_revenue_analysis(sales):
    """
    Analyze monthly revenue trend.
    """

    monthly_summary = sales.copy()

    monthly_summary["year_month"] = (
        monthly_summary["order_purchase_timestamp"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_summary = (
        monthly_summary.groupby("year_month")
        .agg({
            "price": "sum",
            "order_id": "nunique"
        })
    )

    monthly_summary.columns = [
        "total_revenue",
        "total_orders"
    ]

    monthly_summary = monthly_summary.reset_index()

    return monthly_summary

'''-----------------------------------------------------------------------------'''

def customer_analysis(sales):
    """
    Analyze Top Customers by Revenue.
    """

    customer_summary = (
        sales.groupby("customer_unique_id")
        .agg({
            "price": "sum",
            "order_id": "nunique"
        })
    )

    customer_summary.columns = [
        "total_revenue",
        "total_orders"
    ]

    customer_summary = customer_summary.reset_index()

    customer_summary = customer_summary.sort_values(
        by="total_revenue",
        ascending=False
    )

    return customer_summary

'''-----------------------------------------------------------------------------'''

def seller_analysis(sales):
    """
    Analyze Top Sellers by Revenue.
    """

    seller_summary = (
        sales.groupby("seller_id")
        .agg({
            "price": "sum",
            "order_id": "nunique"
        })
    )

    seller_summary.columns = [
        "total_revenue",
        "total_orders"
    ]

    seller_summary = seller_summary.reset_index()

    seller_summary = seller_summary.sort_values(
        by="total_revenue",
        ascending=False
    )
    
    return seller_summary


    '''-----------------------------------------------------------------------------'''
    
def order_status_analysis(sales):
    """
    Analyze Order Status.
    """

    status_summary = (
        sales.groupby("order_status")
        .agg({
            "order_id":"nunique"
        })
    )

    status_summary.columns = ["total_orders"]

    status_summary = status_summary.reset_index()

    status_summary = status_summary.sort_values(
        by="total_orders",
        ascending=False
    )

    return status_summary

'''-----------------------------------------------------------------------------'''

def delivery_analysis(sales):
    """
    Analyze Delivery Performance.
    """

    delivery_summary = sales.copy()

    delivery_summary["delivery_days"] = (
        delivery_summary["order_delivered_customer_date"]
        - delivery_summary["order_purchase_timestamp"]
    ).dt.days

    delivery_summary = delivery_summary["delivery_days"].describe()

    return delivery_summary

    '''-----------------------------------------------------------------------------'''
    
def review_analysis(datasets):
    """
    Analyze Customer Reviews.
    """

    reviews = datasets["olist_order_reviews_dataset"]

    review_summary = (
        reviews.groupby("review_score")
        .size()
        .reset_index(name="total_reviews")
    )

    return review_summary

    '''-----------------------------------------------------------------------------'''

def payment_analysis(datasets):
    """
    Analyze Revenue by Payment Method.
    """

    payments = datasets["olist_order_payments_dataset"]

    payment_summary = (
        payments.groupby("payment_type")
        .agg({
            "payment_value": "sum",
            "order_id": "nunique"
        })
    )

    payment_summary.columns = [
        "total_revenue",
        "total_orders"
    ]

    payment_summary = payment_summary.reset_index()

    payment_summary = payment_summary.sort_values(
        by="total_revenue",
        ascending=False
    )

    return payment_summary