import sys
from pathlib import Path

from test_agent import Base, calls, tc, text


class MCPTests(Base):
    def test_real_stdio_discovery_call_and_policy_denial(self):
        self.cfg["mcp_servers"] = {
            "cards": {
                "command": sys.executable,
                "args": [
                    str(Path(__file__).resolve().parent.parent / "servers/cards.py")
                ],
                "allow_tools": ["get_card"],
                "timeout": 10,
            }
        }
        a = self.create(
            [calls(tc("m1", "mcp_cards_get_card", card_id="BUG-1")), text("Done")]
        )
        a.run()
        self.assertIn("calculate_total", str(self.result(a, "m1")))
        self.assertEqual(
            a.policy.check("mcp_cards_list_cards", {}, "auto").action, "deny"
        )
