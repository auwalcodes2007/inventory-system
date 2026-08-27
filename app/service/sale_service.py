from app.extensions import db
from app.models import Product, Sale, SaleItem, StockMovement
from app.models.stock_movement import StockMovementType, StockMovementReason


def create_sale(user_id, items):
    try:
        if not items:
            raise ValueError(f"The sale requires products and their respective quantites to occur")
        
        # Validate every item
        valid_products = []
        for item in items:
            product = db.session.get(Product, item["product_id"])
            if product is None:
                raise ValueError(f"Sorry, product {item["product_id"]} does not exist.")

            quantity = item["quantity"]
            if quantity < 0:
                raise ValueError(f"Sorry, quantity cannot be less than 0.")

            stock = product.quantity >= quantity
            if not stock:
                raise ValueError(
                    f"Sorry, product {item["product_id"]} does not have enough stock."
                )

            valid_products.append((product, quantity))

        if valid_transaction:
            total = 0
            for info in valid_products:
                info["subtotal"] = info["selling_price"] * item["quantity"]
                total += info["subtotal"]

            sale = Sale(user_id=user_id, total=total)
            db.session.add(sale)
            db.session.flush()

            for info in valid_products:
                sale_item = SaleItem(
                    sale_id=sale.id,
                    product_id=info["product_id"],
                    name=info["product_name"],
                    quantity=info["quantity"],
                    unit_price=info["selling_price"],
                    subtotal=info["subtotal"],
                )
                db.session.add(sale_item)

                product = db.session.get(Product, info["product_id"])
                product.quantity -= info["quantity"]

                stock_movement = StockMovement(
                    user_id=user_id,
                    product_id=info["product_id"],
                    sale_item=sale_item,
                    quantity=info["quantity"],
                    type=StockMovementType.OUT,
                    reason=StockMovementReason.SALE,
                )
                db.session.add(stock_movement)

            db.session.commit()
            print("Transaction successfully completed!!!")

    except Exception as e:
        db.session.rollback()
        print(f"Sorry, transaction wasn't successful. {e}")
