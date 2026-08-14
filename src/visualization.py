import matplotlib.pyplot as plt


def plot_top_categories(category_summary):
    """
    Plot Top 10 Categories by Revenue.
    """

    top_categories = category_summary.head(10)

    plt.figure(figsize=(12, 6))

    plt.barh(
        top_categories["product_category_name"],
        top_categories["total_revenue"]
    )

    plt.gca().invert_yaxis()

    plt.title("Top 10 Product Categories by Revenue", fontsize=14)
    plt.xlabel("Revenue", fontsize=12)
    plt.ylabel("Product Category", fontsize=12)

    plt.grid(axis="x", linestyle="--", alpha=0.4)

    plt.tight_layout()

    plt.savefig(
        "reports/figures/top_10_categories_revenue.png",
        dpi=300
    )

    # plt.show()
    
    
def plot_top_states(state_summary):
    """
    Plot Top 10 States by Revenue.
    """

    top_states = state_summary.head(10)

    plt.figure(figsize=(12, 6))

    plt.barh(
        top_states["customer_state"],
        top_states["total_revenue"]
    )

    plt.gca().invert_yaxis()

    plt.title("Top 10 States by Revenue", fontsize=14)
    plt.xlabel("Revenue", fontsize=12)
    plt.ylabel("State", fontsize=12)

    plt.grid(axis="x", linestyle="--", alpha=0.4)

    plt.tight_layout()

    plt.savefig(
        "reports/figures/top_10_states_revenue.png",
        dpi=300
    )


def plot_monthly_revenue(monthly_summary):
    """
    Plot Monthly Revenue Trend.
    """

    plt.figure(figsize=(12,6))

    plt.plot(
        monthly_summary["year_month"],
        monthly_summary["total_revenue"],
        marker="o"
    )

    plt.title("Monthly Revenue Trend", fontsize=14)
    plt.xlabel("Month", fontsize=12)
    plt.ylabel("Revenue", fontsize=12)

    plt.xticks(rotation=45)

    plt.grid(alpha=0.4)

    plt.tight_layout()

    plt.savefig(
        "reports/figures/monthly_revenue_trend.png",
        dpi=300
    )
    
    
def plot_top_customers(customer_summary):
    """
    Plot Top 10 Customers by Revenue.
    """

    top_customers = customer_summary.head(10)

    plt.figure(figsize=(12,6))

    plt.barh(
        top_customers["customer_unique_id"],
        top_customers["total_revenue"]
    )

    plt.gca().invert_yaxis()

    plt.title("Top 10 Customers by Revenue")

    plt.xlabel("Revenue")

    plt.ylabel("Customer")

    plt.grid(axis="x", alpha=0.4)

    plt.tight_layout()

    plt.savefig(
        "reports/figures/top_customers.png",
        dpi=300
    )



def plot_top_sellers(seller_summary):
    """
    Plot Top 10 Sellers by Revenue.
    """

    top_sellers = seller_summary.head(10)

    plt.figure(figsize=(12,6))

    plt.barh(
        top_sellers["seller_id"],
        top_sellers["total_revenue"]
    )

    plt.gca().invert_yaxis()

    plt.title("Top 10 Sellers by Revenue")

    plt.xlabel("Revenue")

    plt.ylabel("Seller")

    plt.grid(axis="x", alpha=0.4)

    plt.tight_layout()

    plt.savefig(
        "reports/figures/top_sellers.png",
        dpi=300
    )

    
    

def plot_order_status(status_summary):
    """
    Plot Order Status Distribution.
    """

    plt.figure(figsize=(10, 5))

    plt.bar(
        status_summary["order_status"],
        status_summary["total_orders"]
    )

    plt.title("Order Status Distribution")

    plt.xlabel("Order Status")

    plt.ylabel("Number of Orders")

    plt.xticks(rotation=20)

    plt.grid(axis="y", alpha=0.4)

    plt.tight_layout()

    plt.savefig(
        "reports/figures/order_status_distribution.png",
        dpi=300
    )
    
    
def plot_review_distribution(review_summary):
    """
    Plot Customer Review Distribution.
    """

    plt.figure(figsize=(8,5))

    plt.bar(
        review_summary["review_score"],
        review_summary["total_reviews"]
    )

    plt.title("Customer Review Distribution")

    plt.xlabel("Review Score")

    plt.ylabel("Number of Reviews")

    plt.xticks(review_summary["review_score"])

    plt.grid(axis="y", alpha=0.4)

    plt.tight_layout()

    plt.savefig(
        "reports/figures/review_distribution.png",
        dpi=300
    )
    
def plot_payment_methods(payment_summary):
    """
    Plot Revenue by Payment Method.
    """

    plt.figure(figsize=(8,5))

    plt.bar(
        payment_summary["payment_type"],
        payment_summary["total_revenue"]
    )

    plt.title("Revenue by Payment Method")

    plt.xlabel("Payment Method")

    plt.ylabel("Revenue")

    plt.xticks(rotation=20)

    plt.grid(axis="y", alpha=0.4)

    plt.tight_layout()

    plt.savefig(
        "reports/figures/payment_methods.png",
        dpi=300
    )


    # plt.show()
