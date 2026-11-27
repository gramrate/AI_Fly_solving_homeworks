from test_agent import Base, calls, tc, text


class SkillsTests(Base):
    def test_model_can_discover_then_load_without_changing_permissions(self):
        root = self.tmp / "skills" / "fix"
        root.mkdir(parents=True)
        (root / "SKILL.md").write_text(
            "---\nname: fix\ndescription: Diagnose bugs\n---\nRead the failing test first."
        )
        self.cfg["skills_dir"] = str(root.parent)
        a = self.create([calls(tc("s1", "load_skill", skill_name="fix")), text("OK")])
        a.run()
        self.assertIn("Diagnose bugs", self.llm.requests[0][0]["content"])
        self.assertNotIn(
            "Read the failing test first.", self.llm.requests[0][0]["content"]
        )
        self.assertIn("Read the failing test first.", self.result(a, "s1")["content"])
        self.assertTrue(any(e["type"] == "skill_loaded" for e in a.state["events"]))
