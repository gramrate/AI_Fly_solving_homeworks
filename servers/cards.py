"""Read-only teaching cards. No filesystem paths or external accounts accepted."""

from mcp.server.fastmcp import FastMCP

server = FastMCP("teaching-cards")
CARDS = {
    "BUG-1": {
        "id": "BUG-1",
        "title": "Incorrect discount",
        "description": "calculate_total in order.py subtracts the discount as an amount. Apply a percentage discount, reject percentages outside 0..100 and verify the tests.",
    }
}


@server.tool()
def get_card(card_id: str) -> dict:
    """Read a teaching bug card by ID."""
    if card_id not in CARDS:
        raise ValueError("Unknown card")
    return CARDS[card_id]


@server.tool()
def list_cards() -> list:
    """List available teaching cards."""
    return list(CARDS.values())


if __name__ == "__main__":
    server.run(transport="stdio")
