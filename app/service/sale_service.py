from app.extensions import db
from app.models import Product, Sale, SaleItem, StockMovement


def create_sale(user_id, items):
    # Validate every item
    try:
        valid_transaction = False
        product_info = []
        for item in items:
            product = db.session.get(Product, item["product_id"])
            quantity = item["quantity"]
            stock = product.quantity >= quantity
            if product and quantity > 0 and stock:
                valid_transaction = True
            product_info.append(
                {
                    "product_id": product.id,
                    "product_name": product.name,
                    "selling_price": product.selling_price,
                    "quantity": quantity,
                }
            )

        if valid_transaction:
            total = 0
            for info in product_info:
                info["subtotal"] = info["selling_price"] * item["quantity"]
                total += info["subtotal"]

            sale = Sale(user_id=user_id, total=total)
            db.session.flush()

            for info in product_info:
                sale_item = SaleItem(
                    sale_id=sale.id,
                    product_id=info["product_id"],
                    name=info["product_name"],
                    quantity=info["quantity"],
                    unit_price=info["selling_price"],
                    subtotal=info["subtotal"],
                )
                product = db.session.get(Product, info["product_id"])
                product.quantity -= info["quantity"]

                stock_movement = StockMovement()

            

    except Exception as e:
        db.session.rollback
        print(f"Sorry, transaction wasn't successful. {e}")
