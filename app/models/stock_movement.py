from app.extensions import db
from sqlalchemy import ForeignKey, Enum as SQLEnum, DateTime, CheckConstraint
from sqlalchemy.orm import mapped_column, Mapped, relationship
from datetime import datetime, timezone
from enum import Enum
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from app.models.user import User
    from app.models.product import Product
    from app.models.sale_item import SaleItem

class StockMovementType(str, Enum):
    IN = "in"
    OUT = "out"

class StockMovementReason(str, Enum):
    PURCHASE = "purchase"
    SALE = "sale"
    DAMAGE = "damage"
    THEFT = "theft"
    ADJUSTMENT = "adjustment"
    RETURN = "return"


class StockMovement(db.Model):
    __tablename__ = 'stock_movements'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), nullable=False)
    sale_item_id: Mapped[int | None] = mapped_column(ForeignKey("sale_items.id"), nullable=True, unique=True)
    quantity: Mapped[int] = mapped_column(nullable=False)
    type: Mapped[StockMovementType] = mapped_column(SQLEnum(StockMovementType, native_enum=False), nullable=False)
    reason: Mapped[StockMovementReason] = mapped_column(SQLEnum(StockMovementReason, native_enum=False), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    # relationships
    user: Mapped["User"] = relationship(back_populates="stock_movements")
    product: Mapped["Product"] = relationship(back_populates="stock_movements")
    sale_item: Mapped["SaleItem"] = relationship(back_populates="stock_movement")

    __table_args__ = (
        CheckConstraint(
            "type = 'IN' AND quantity > 0 OR type = 'OUT' AND quantity < 0",
            name = "check_movement_type_quantity"
            ),
    )
    
