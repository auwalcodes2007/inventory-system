from app.extensions import db
from sqlalchemy import Numeric, DateTime, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional, TYPE_CHECKING
from decimal import Decimal
from datetime import datetime, timezone


if TYPE_CHECKING:
    from app.models.sale_item import SaleItem
    from app.models.stock_movement import StockMovement

class Product(db.Model):
    __tablename__ = 'products'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    category: Mapped[str] = mapped_column(nullable=False)
    sku: Mapped[str] = mapped_column(nullable=False, unique=True)
    barcode: Mapped[Optional[str]] = mapped_column(nullable=True, unique=True)
    selling_price: Mapped[Decimal] = mapped_column(Numeric(precision=10, scale=2), nullable=False)
    cost_price: Mapped[Decimal] = mapped_column(Numeric(precision=10, scale=2), nullable=False)
    quantity: Mapped[int] = mapped_column(nullable=False)
    low_stock_threshold: Mapped[int] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    # relationship
    sale_items: Mapped[list['SaleItem']] = relationship(back_populates='product')
    stock_movements: Mapped[list['StockMovement']] = relationship(back_populates='product')

    __table_args__ = (
        CheckConstraint('quantity >= 0', name="check_quantity_non_negative"), 
        CheckConstraint('selling_price >= 0', name="check_selling_price_non_negative"),
        CheckConstraint('cost_price >= 0', name="check_cost_price_non_negative"),
        CheckConstraint('low_stock_threshold >= 0', name="check_low_stock_threshold_non_negative")
    )