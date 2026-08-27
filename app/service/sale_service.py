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

        total = 0
        for product, quantity in valid_products:
            subtotal = product.selling_price * quantity
            total += subtotal

        sale = Sale(user_id=user_id, total=total)
        db.session.add(sale)
        db.session.flush()

        for product, quantity in valid_products:
            sale_item = SaleItem(
                sale_id=sale.id,
                product_id=product.id,
                name=product.name,
                quantity=quantity,
                unit_price=product.selling_price,
                subtotal=product.selling_price * quantity,
            )
            db.session.add(sale_item)

            product.quantity -= quantity

            stock_movement = StockMovement(
                user_id=user_id,
                product_id=product.id,
                sale_item=sale_item,
                quantity=-quantity,
                type=StockMovementType.OUT,
                reason=StockMovementReason.SALE,
            )
            db.session.add(stock_movement)

        db.session.commit()
        print("Transaction successfully completed!!!")

    except Exception as e:
        db.session.rollback()
        print(f"Sorry, transaction wasn't successful. {e}")
