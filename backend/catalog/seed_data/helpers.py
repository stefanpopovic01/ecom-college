"""Small helpers that keep the catalog files short."""
import json
from decimal import Decimal
from pathlib import Path

FOLDER = Path(__file__).parent
CREDITS = json.loads((FOLDER / "photo_credits.json").read_text(encoding="utf-8"))


def variant(sku, price, stock, compare_at_price=None, **options):
    """One thing the customer can buy: variant("X-1", "990.00", 5, Boja="Crna"). No options = sold in one form."""
    return {
        "sku": sku,
        "price": Decimal(price),
        "compare_at_price": Decimal(compare_at_price) if compare_at_price else None,
        "attributes": options,
        "stock": stock,
    }


def photo(photo_id, alt=""):
    """The photo photos/<photo_id>.webp, with its author, license and source from photo_credits.json."""
    return {"id": photo_id, "file": FOLDER / "photos" / f"{photo_id}.webp", "alt": alt, **CREDITS[photo_id]}


def photos(slug, *alts):
    """A product's photos: photos/<slug>-1.webp, <slug>-2.webp and so on, one for each description."""
    return [photo(f"{slug}-{number}", alt) for number, alt in enumerate(alts, start=1)]
