
from src.data_loader import load_data
from src.analysis import data_quality_report
from src.cleaning import clean_data
from src.export import save_cleaned_data
from src.analysis import create_sales_dataset
from src.analysis import sales_kpis
from src.analysis import category_analysis
from src.visualization import plot_top_categories
from src.analysis import category_insights
from src.analysis import state_analysis
from src.visualization import plot_top_states
from src.analysis import monthly_revenue_analysis
from src.visualization import plot_monthly_revenue
from src.analysis import customer_analysis
from src.visualization import plot_top_customers
from src.analysis import seller_analysis
from src.visualization import plot_top_sellers
from src.analysis import order_status_analysis
from src.visualization import plot_order_status
from src.analysis import delivery_analysis
from src.analysis import review_analysis
from src.visualization import plot_review_distribution
from src.analysis import payment_analysis
from src.visualization import plot_payment_methods
from src.export import export_to_csv

'''-----------------------------------------------------------------------------'''
def main():

    print("=" * 70)
    print("BRAZILIAN E-COMMERCE ANALYTICS PROJECT")
    print("=" * 70)

    # Step 1: Load all datasets
    datasets = load_data()

    # Step 2: Initial Data Quality Report
    data_quality_report(datasets)

    # Step 3: Clean datasets
    datasets = clean_data(datasets)

    save_cleaned_data(datasets)

    print("\n✅ Cleaned datasets saved successfully.")
    
    '''-----------------------------------------------------------------------------'''
    
    sales = create_sales_dataset(datasets)

    kpis = sales_kpis(sales)

    print("\n" + "=" * 50)
    print("EXECUTIVE SALES KPIs")
    print("=" * 50)

    print(f"Total Revenue          : ${kpis['total_revenue']:,.2f}")
    print(f"Total Orders           : {kpis['total_orders']:,}")
    print(f"Average Order Value    : ${kpis['average_order_value']:,.2f}")
    print(f"Average Items / Order  : {kpis['average_items_per_order']:.2f}")
    
    '''-----------------------------------------------------------------------------'''
    category_summary = category_analysis(sales)

    insights = category_insights(category_summary)
    
    print("\n" + "=" * 50)
    print("CATEGORY INSIGHTS")
    print("=" * 50)

    print(f"Highest Revenue Category : {insights['highest_revenue_category']}")
    print(f"Revenue                  : ${insights['highest_revenue']:,.2f}")

    print()

    print(f"Highest Units Sold Category : {insights['highest_units_sold_category']}")
    print(f"Units Sold                 : {insights['highest_units_sold']:,}")

    print()

    print(f"Highest Average Price Category : {insights['highest_average_price_category']}")
    print(f"Average Price                 : ${insights['highest_average_price']:,.2f}")
    
    plot_top_categories(category_summary)
    
    '''-----------------------------------------------------------------------------'''
    state_summary = state_analysis(sales)

    print("\n" + "=" * 50)
    print("STATE PERFORMANCE")
    print("=" * 50)

    print(state_summary.head(10))
    
    plot_top_states(state_summary)
    
    
    monthly_summary = monthly_revenue_analysis(sales)
    
    '''-----------------------------------------------------------------------------'''

    print("\n" + "=" * 50)
    print("MONTHLY REVENUE")
    print("=" * 50)

    print(monthly_summary)

    plot_monthly_revenue(monthly_summary)
    
    '''-----------------------------------------------------------------------------'''
    
    customer_summary = customer_analysis(sales)

    print("\n" + "=" * 50)
    print("TOP CUSTOMERS")
    print("=" * 50)

    print(customer_summary.head(10))

    plot_top_customers(customer_summary)

    '''-----------------------------------------------------------------------------'''
    

    seller_summary = seller_analysis(sales)

    print("\n"+"="*50)
    print("TOP SELLERS")
    print("="*50)

    print(seller_summary.head(10))

    plot_top_sellers(seller_summary)

    '''-----------------------------------------------------------------------------'''
   
   
    status_summary = order_status_analysis(sales)

    print("\n" + "=" * 50)
    print("ORDER STATUS")
    print("=" * 50)

    print(status_summary)

    plot_order_status(status_summary)
    
    '''-----------------------------------------------------------------------------'''
    
    delivery_summary = delivery_analysis(sales)

    print("\n" + "=" * 50)
    print("DELIVERY PERFORMANCE")
    print("=" * 50)

    print(delivery_summary)
    
    '''-----------------------------------------------------------------------------'''
    
    review_summary = review_analysis(datasets)

    print("\n" + "=" * 50)
    print("CUSTOMER REVIEW ANALYSIS")
    print("=" * 50)

    print(review_summary)

    plot_review_distribution(review_summary)
    
    '''-----------------------------------------------------------------------------'''
    
    payment_summary = payment_analysis(datasets)

    print("\n" + "=" * 50)
    print("PAYMENT METHOD ANALYSIS")
    print("=" * 50)

    print(payment_summary)

    plot_payment_methods(payment_summary)
    
    '''-----------------------------------------------------------------------------'''
    
    export_to_csv(category_summary, "category_summary")
    export_to_csv(state_summary, "state_summary")
    export_to_csv(monthly_summary, "monthly_summary")
    export_to_csv(customer_summary, "customer_summary")
    export_to_csv(seller_summary, "seller_summary")
    export_to_csv(status_summary, "order_status_summary")
    export_to_csv(payment_summary, "payment_summary")
    export_to_csv(review_summary, "review_summary")
    export_to_csv(sales, "sales_dataset")
    
if __name__ == "__main__":
    main()