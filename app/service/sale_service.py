from app.extensions import db
from app.models import Product, Sale, SaleItem, StockMovement
from app.models.stock_movement import StockMovementType, StockMovementReason


def create_sale(user_id, items):
    try:
        if not items:
            raise ValueError(f"The sale requires products and their respective quantites to occur")

        # Check for duplicates
        merged_products = {}
        for item in items:
            merged_products[item["product_id"]] = merged_products.get(item["product_id"], 0) + item["quantity"]

        
        # Validate every item
        valid_products = []
        for product_id, quantity in merged_products.items():
            product = db.session.get(Product, product_id)
            if product is None:
                raise ValueError(f"Sorry, product {product_id} does not exist.")

            if quantity <= 0:
                raise ValueError(f"Sorry, quantity must be greater than 0.")

            stock = product.quantity >= quantity
            if not stock:
                raise ValueError(
                    f"Sorry, product {product_id} does not have enough stock."
                )

            valid_products.append((product, quantity))

        # Calculate total and subtotal
        total = 0
        item_info = []
        for product, quantity in valid_products:
            subtotal = product.selling_price * quantity
            total += subtotal
            item_info.append((product, quantity, subtotal))

        # Create Sale Record
        sale = Sale(user_id=user_id, total=total)
        db.session.add(sale)
        db.session.flush()

        # Create Line Items, update stock, and record movement audit
        for product, quantity, subtotal in item_info:
            sale_item = SaleItem(
                sale_id=sale.id,
                product_id=product.id,
                name=product.name,
                quantity=quantity,
                unit_price=product.selling_price,
                subtotal=subtotal,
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
        return sale

    except Exception as e:
        db.session.rollback()
        raise
