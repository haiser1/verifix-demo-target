from app.models import InventoryCheckResult, InventoryItem

_STOCK: dict[str, int] = {
    "sku_widget": 120,
    "sku_gadget": 40,
    "sku_cable": 0,
}


def check_inventory(items: list[InventoryItem]) -> InventoryCheckResult:
    if not items:
        raise ValueError("items must not be empty")
    primary = items[0]
    on_hand = _STOCK.get(primary.sku, 0)
    return InventoryCheckResult(
        checked_sku=primary.sku,
        requested_quantity=primary.quantity,
        available=on_hand >= primary.quantity,
    )
