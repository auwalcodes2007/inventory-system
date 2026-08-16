from sqlalchemy import DateTime, ForeignKey, Numeric, CheckConstraint
from sqlalchemy.orm import mapped_column, Mapped, relationship
from datetime import datetime, timezone
from app.extensions import db
from decimal import Decimal
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from app.models.sale import Sale
    from app.models.product import Product


class SaleItem(db.Model):
    __tablename__ = 'sale_items'
    id: Mapped[int] = mapped_column(primary_key=True)
    sale_id: Mapped[int] = mapped_column(ForeignKey("sales.id"), nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), nullable=False)
    name: Mapped[str] = mapped_column(nullable=False)
    quantity: Mapped[int] = mapped_column(nullable=False)
    unit_price: Mapped[Decimal] = mapped_column(Numeric(precision=10, scale=2), nullable=False)
    subtotal: Mapped[Decimal] = mapped_column(Numeric(precision=10, scale=2), nullable=False)

    # relationships
    sale: Mapped["Sale"] = relationship(back_populates='sale_items')
    product: Mapped["Product"] = relationship(back_populates='sale_items')


    __table_args__ = (
        CheckConstraint("quantity > 0", name="check_quantity_greater_than_zero"),
        CheckConstraint("unit_price >= 0", name="check_unit_price_non_negative"),
        CheckConstraint("subtotal >= 0", name="check_sub_total_non_negative")
    )