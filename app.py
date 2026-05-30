import random
from datetime import datetime, timedelta
from io import BytesIO

import pandas as pd
import streamlit as st


def generate_synthetic_orders(num_orders=1000):
    """Generate synthetic e-commerce order records using Python built-in structures."""
    categories = {
        "Electronics": ["Wireless Headphones", "Smartphone", "Laptop", "Bluetooth Speaker", "Smartwatch"],
        "Clothing": ["Denim Jacket", "Running Shoes", "Yoga Leggings", "Classic T-Shirt", "Winter Scarf"],
        "Home Essentials": ["Air Purifier", "Ceramic Cookware Set", "LED Desk Lamp", "Memory Foam Pillow", "Bath Towel Set"],
    }

    # A small list of customers to simulate repeat purchase behavior.
    customers = [f"Customer {i:03d}" for i in range(1, 61)]

    # Base price mapping for each product.
    base_prices = {
        "Wireless Headphones": 85,
        "Smartphone": 520,
        "Laptop": 950,
        "Bluetooth Speaker": 75,
        "Smartwatch": 175,
        "Denim Jacket": 80,
        "Running Shoes": 120,
        "Yoga Leggings": 45,
        "Classic T-Shirt": 25,
        "Winter Scarf": 30,
        "Air Purifier": 140,
        "Ceramic Cookware Set": 220,
        "LED Desk Lamp": 55,
        "Memory Foam Pillow": 65,
        "Bath Towel Set": 40,
    }

    start_date = datetime.today() - timedelta(days=90)
    orders = []

    for order_id in range(1, num_orders + 1):
        customer_name = random.choice(customers)
        category = random.choice(list(categories.keys()))
        product_name = random.choice(categories[category])
        quantity = random.randint(1, 4)

        # Use a small random factor to vary price, simulating discounts or upgrades.
        unit_price = round(base_prices[product_name] * random.uniform(0.9, 1.15), 2)
        total_price = round(unit_price * quantity, 2)

        order_date = start_date + timedelta(days=random.randint(0, 90))

        orders.append(
            {
                "Order ID": f"ORD{order_id:05d}",
                "Order Date": order_date.strftime("%Y-%m-%d"),
                "Customer Name": customer_name,
                "Category": category,
                "Product Name": product_name,
                "Quantity": quantity,
                "Unit Price": unit_price,
                "Total Price": total_price,
            }
        )

    return orders


def compute_product_frequency(orders):
    """Count how often each product appears in the order set."""
    frequency = {}
    for order in orders:
        product = order["Product Name"]
        frequency[product] = frequency.get(product, 0) + order["Quantity"]
    return frequency


def compute_category_profit(orders):
    """Aggregate revenue by product category."""
    category_revenue = {}
    for order in orders:
        category = order["Category"]
        category_revenue[category] = category_revenue.get(category, 0) + order["Total Price"]
    return category_revenue


def compute_customer_spending(orders):
    """Aggregate total spending per customer."""
    spending = {}
    for order in orders:
        customer = order["Customer Name"]
        spending[customer] = spending.get(customer, 0) + order["Total Price"]
    return spending


def classify_customers(spending):
    """Classify customers into segments based on their total spending."""
    segments = {}
    for customer, amount in spending.items():
        if amount >= 3000:
            segment = "Platinum"
        elif amount >= 2000:
            segment = "Gold"
        elif amount >= 1000:
            segment = "Silver"
        else:
            segment = "Bronze"
        segments[customer] = segment
    return segments


def orders_to_excel_bytes(orders):
    df = pd.DataFrame(orders)
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Orders")
    return output.getvalue()


def main():
    st.set_page_config(
        page_title="E-Commerce Analytics Dashboard",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.title("E-Commerce Customer Order Analytics")
    st.markdown(
        "Use this dashboard to explore synthetic order activity, product performance, customer segments, and category revenue."
    )

    num_records = st.sidebar.slider("Select number of synthetic orders", 100, 1000, 1000, step=100)
    orders = generate_synthetic_orders(num_records)

    total_orders = len(orders)
    unique_customers = len({order["Customer Name"] for order in orders})
    total_revenue = sum(order["Total Price"] for order in orders)
    unique_categories = {order["Category"] for order in orders}

    product_frequency = compute_product_frequency(orders)
    category_profit = compute_category_profit(orders)
    customer_spending = compute_customer_spending(orders)
    customer_segments = classify_customers(customer_spending)

    top_products = sorted(product_frequency.items(), key=lambda x: x[1], reverse=True)[:8]
    top_categories = sorted(category_profit.items(), key=lambda x: x[1], reverse=True)
    segment_counts = {}
    for segment in customer_segments.values():
        segment_counts[segment] = segment_counts.get(segment, 0) + 1

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Orders", total_orders)
    col2.metric("Unique Customers", unique_customers)
    col3.metric("Total Revenue", f"${total_revenue:,.2f}")
    col4.metric("Category Count", len(unique_categories))

    with st.expander("See summary tables and analytics details"):
        st.subheader("Top Purchased Products")
        st.table(
            pd.DataFrame(top_products, columns=["Product Name", "Total Quantity Sold"])
        )

        st.subheader("Revenue by Category")
        st.table(
            pd.DataFrame(top_categories, columns=["Category", "Total Revenue"])
        )

        st.subheader("Customer Segments")
        st.table(
            pd.DataFrame(
                sorted(segment_counts.items(), key=lambda x: x[1], reverse=True),
                columns=["Segment", "Number of Customers"],
            )
        )

    st.subheader("Interactive Visualizations")
    chart1, chart2 = st.columns(2)

    chart1.bar_chart(
        pd.DataFrame(top_products, columns=["Product Name", "Total Quantity Sold"]).set_index("Product Name")
    )
    chart2.bar_chart(
        pd.DataFrame(top_categories, columns=["Category", "Total Revenue"]).set_index("Category")
    )

    st.subheader("Customer Spending Segmentation")
    st.bar_chart(
        pd.DataFrame(
            sorted(segment_counts.items(), key=lambda x: x[1], reverse=True),
            columns=["Segment", "Number of Customers"],
        ).set_index("Segment")
    )

    st.subheader("Export Data")
    excel_data = orders_to_excel_bytes(orders)
    st.download_button(
        label="Download orders as Excel",
        data=excel_data,
        file_name="synthetic_orders.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )

    with st.expander("View raw order records"):
        st.dataframe(pd.DataFrame(orders))

    st.markdown(
        "---\n"
        "### Analysis Notes\n"
        "- Product frequency uses a dictionary keyed by product name and accumulates quantities.\n"
        "- Category profitability groups revenue by category to identify the most profitable segments.\n"
        "- Customer spending is aggregated per customer and then classified into segments." 
    )


if __name__ == "__main__":
    main()
