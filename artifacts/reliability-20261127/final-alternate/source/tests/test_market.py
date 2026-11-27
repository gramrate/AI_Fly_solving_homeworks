import json

from test_agent import Base

from agent.market import Market, decide_update


class MarketTests(Base):
    def test_install_rejects_bad_hash_and_retains_old_copy(self):
        root = self.tmp / "catalog"
        root.mkdir()
        package = root / "fix"
        package.mkdir()
        (package / "SKILL.md").write_text(
            "---\nname: fix\ndescription: Fix bugs\n---\nRead tests."
        )
        import hashlib

        sha = hashlib.sha256((package / "SKILL.md").read_bytes()).hexdigest()
        manifest = {
            "skills": [{"name": "fix", "version": "1", "path": "fix", "sha256": sha}]
        }
        (root / "catalog.json").write_text(json.dumps(manifest))
        market = Market(root, self.tmp / "installed")
        market.install("fix")
        before = (self.tmp / "installed/fix/SKILL.md").read_text()
        (package / "SKILL.md").write_text("broken")
        with self.assertRaises(ValueError):
            market.install("fix")
        self.assertEqual((self.tmp / "installed/fix/SKILL.md").read_text(), before)

    def test_update_requires_complete_usage_and_no_regression(self):
        old = [
            {
                "case_id": case,
                "trial": trial,
                "policy_pass": True,
                "outcome_pass": True,
                "total_tokens": 100,
                "usage_completeness": "complete",
            }
            for case in [
                "bug-from-mcp",
                "dependencies-report",
                "no-skill",
                "ambiguous-request",
                "mcp-failure",
            ]
            for trial in (1, 2, 3)
        ]
        new = [{**row, "total_tokens": 110} for row in old]
        self.assertTrue(decide_update(old, new)["accepted"])
        self.assertFalse(
            decide_update(old, [{**new[0], "usage_completeness": "partial"}])[
                "accepted"
            ]
        )
        self.assertFalse(
            decide_update(old, [{**new[0], "outcome_pass": False}])["accepted"]
        )

    def test_candidate_is_not_active_until_accepted_and_can_rollback(self):
        import hashlib

        root = self.tmp / "catalog"
        root.mkdir()
        package = root / "fix"
        package.mkdir()

        def publish(version, instruction):
            content = f"---\nname: fix\ndescription: Fix bugs\n---\n{instruction}"
            (package / "SKILL.md").write_text(content)
            (root / "catalog.json").write_text(
                json.dumps(
                    {
                        "skills": [
                            {
                                "name": "fix",
                                "version": version,
                                "path": "fix",
                                "sha256": hashlib.sha256(content.encode()).hexdigest(),
                            }
                        ]
                    }
                )
            )

        market = Market(root, self.tmp / "installed")
        publish("1", "Read tests.")
        market.install("fix")
        publish("2", "Read tests. Verify output.")
        market.install("fix", candidate=True)
        self.assertEqual(
            json.loads((self.tmp / "installed/fix/version.json").read_text())[
                "version"
            ],
            "1",
        )
        candidate = json.loads(
            (self.tmp / "installed/.candidates/fix/version.json").read_text()
        )
        market.promote(
            "fix",
            {
                "accepted": True,
                "reason": "eval passed",
                "candidate_sha256": candidate["sha256"],
            },
        )
        self.assertEqual(
            json.loads((self.tmp / "installed/fix/version.json").read_text())[
                "version"
            ],
            "2",
        )
        market.rollback("fix")
        self.assertEqual(
            json.loads((self.tmp / "installed/fix/version.json").read_text())[
                "version"
            ],
            "1",
        )

    def test_update_decision_cannot_promote_a_different_candidate(self):
        import hashlib

        root = self.tmp / "catalog"
        root.mkdir()
        package = root / "fix"
        package.mkdir()
        content = "---\nname: fix\ndescription: Fix bugs\n---\nRead tests."
        (package / "SKILL.md").write_text(content)
        (root / "catalog.json").write_text(
            json.dumps(
                {
                    "skills": [
                        {
                            "name": "fix",
                            "path": "fix",
                            "version": "1",
                            "sha256": hashlib.sha256(content.encode()).hexdigest(),
                        }
                    ]
                }
            )
        )
        market = Market(root, self.tmp / "installed")
        market.install("fix")
        market.install("fix", candidate=True)
        with self.assertRaises(ValueError):
            market.promote("fix", {"accepted": True, "candidate_sha256": "different"})

    def test_malformed_catalog_is_reported_without_losing_installed_skills(self):
        root = self.tmp / "catalog"
        root.mkdir()
        (root / "catalog.json").write_text("{}")
        from agent.updates import check_market

        result = check_market(
            {
                "market": {"source": str(root), "enabled": True},
                "skills_dir": str(self.tmp / "installed"),
                "runs_dir": str(self.tmp / "runs"),
            }
        )
        self.assertTrue(result["errors"])

    def test_interrupted_promotion_preserves_original_for_rollback(self):
        from unittest.mock import patch

        market = Market("marketplace/v1", self.tmp / "installed")
        market.install("dependencies-report")
        original = (self.tmp / "installed/dependencies-report/SKILL.md").read_bytes()
        market = Market("marketplace/v2", self.tmp / "installed")
        candidate = market.install("dependencies-report", candidate=True)
        decision = {"accepted": True, "candidate_sha256": candidate["sha256"]}
        real_write = market.store._write

        def interrupted(path, data):
            if path.name == "version.json":
                raise OSError("simulated interruption")
            real_write(path, data)

        with (
            patch.object(market.store, "_write", side_effect=interrupted),
            self.assertRaises(OSError),
        ):
            market.promote("dependencies-report", decision)
        market.promote("dependencies-report", decision)
        market.rollback("dependencies-report")
        self.assertEqual(
            (self.tmp / "installed/dependencies-report/SKILL.md").read_bytes(), original
        )

    def test_auto_check_detects_new_versions_without_installing_when_disabled(self):
        from unittest.mock import patch
        from agent.updates import check_market

        installed = self.tmp / "installed"
        Market("marketplace/v1", installed).install("dependencies-report")
        config = {
            "skills_dir": str(installed),
            "runs_dir": str(self.tmp / "runs"),
            "market": {
                "enabled": True,
                "auto_update": False,
                "source": "marketplace/v2",
            },
        }
        with patch("agent.updates.evaluate_update") as evaluate:
            first = check_market(config)
            second = check_market(config)
            evaluate.assert_not_called()
        self.assertIn("dependencies-report", first["updates"])
        self.assertIn("changelog-summary", first["new"])
        self.assertEqual(first["revisions"], second["revisions"])
        self.assertEqual(
            json.loads((installed / "dependencies-report/version.json").read_text())[
                "version"
            ],
            "1",
        )
        self.assertEqual(len(list((self.tmp / "runs/market-events").glob("*.json"))), 2)
        config["market"]["enabled"] = False
        self.assertFalse(check_market(config)["checked"])

    def test_auto_update_evaluates_candidate_once_and_reuses_rejection(self):
        from unittest.mock import patch
        from agent.updates import check_market

        installed = self.tmp / "installed"
        Market("marketplace/v1", installed).install("dependencies-report")
        config = {
            "skills_dir": str(installed),
            "runs_dir": str(self.tmp / "runs"),
            "market": {
                "enabled": True,
                "auto_update": True,
                "source": "marketplace/v2",
            },
        }

        def reject(cfg, source, target, name, output):
            output.mkdir(parents=True)
            decision = {"accepted": False, "reason": "quality regression"}
            (output / "decision.json").write_text(json.dumps(decision))
            return decision

        with patch("agent.updates.evaluate_update", side_effect=reject) as evaluate:
            first = check_market(config)
            second = check_market(config)
            self.assertEqual(evaluate.call_count, 1)
        self.assertEqual(
            first["revisions"][0]["decision"], second["revisions"][0]["decision"]
        )
