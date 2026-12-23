def calculate_product_metrics(orders):
    """Calculates total revenue and average quantity sold for each product.

    Args:
        orders (list of dict): Each record contains 'product_id', 'quantity', and 'price'.

    Returns:
        dict: {
            'total_revenue_by_product': {product_id: total_revenue},
            'average_quantity_sold_by_product': {product_id: avg_quantity}
        }
    """
    if not orders:
        return {}

    revenue_by_product = {}
    quantity_sum = {}
    quantity_count = {}

    for order in orders:
        pass

    avg_qty_by_product = {}

    return {}

def most_frequent_product_per_customer(orders):
    """Finds the most frequently ordered product for each customer.

    Args:
        orders (list of dict): Each record contains 'customer_id' and 'product_id'.

    Returns:
        dict: {customer_id: most_frequent_product_id}
    """
    if not orders:
        return {}

    customer_product_counts = {}

    for order in orders:
        pass

    most_frequent_products = {}

    return most_frequent_products

def calculate_overall_metrics(orders):
    """Calculates overall business metrics from order data.

    Args:
        orders (list of dict): Each record contains 'order_id', 'customer_id',
                                  'product_id', 'quantity', and 'price'.

    Returns:
        dict: {
            'total_revenue': float,
            'total_orders': int,
            'total_customers': int,
            'unique_products_sold': int
        }
    """
    if not orders:
        return {}

    total_revenue = 0
    total_orders = set()
    total_customers = set()
    total_products = set()

    for order in orders:
        pass

    return {
        'total_revenue': total_revenue,
        'total_orders': len(total_orders),
        'total_customers': len(total_customers),
        'unique_products_sold': len(total_products)
    }

def generate_report(product_metrics, overall_metrics, frequent_products):
    """Generates a formatted report summarizing product, customer, and overall metrics.

    Args:
        product_metrics (dict)
        overall_metrics (dict)
        frequent_products (dict)

    Returns:
        str: Formatted text report
    """
    lines = []

    lines.append("=== Business Metrics Report ===\n")

    lines.append(">> Overall Metrics:")
    for key, value in overall_metrics.items():
        lines.append(f"  {key.replace('_', ' ').title()}: {value}")
    lines.append("")

    lines.append(">> Product Metrics:")

    lines.append(">> Most Frequently Purchased Product Per Customer:")

    return "\n".join(lines)

def main():
    """Coordinates the full data analysis workflow from input to reporting."""
    data = {
        'order_id': [1, 1, 2, 3, 3, 4, 5, 5, 5],
        'customer_id': [101, 101, 102, 103, 103, 104, 105, 105, 105],
        'product_id': ['Laptop', 'Mouse', 'Laptop', 'Keyboard', 'Mouse', 'Monitor', 'Charger', 'Mouse', 'Keyboard'],
        'quantity': [1, 2, 1, 1, 2, 1, 1, 3, 1],
        'price': [1200.0, 25.0, 1250.0, 75.0, 28.0, 300.0, 45.0, 26.0, 80.0]
    }

    orders = [
        {
            'order_id': data['order_id'][i],
            'customer_id': data['customer_id'][i],
            'product_id': data['product_id'][i],
            'quantity': data['quantity'][i],
            'price': data['price'][i]
        }
        for i in range(len(data['order_id']))
    ]

    print(report)

if __name__ == "__main__":
    main()
