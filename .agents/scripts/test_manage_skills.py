import json
import shutil
import tempfile
import unittest
from pathlib import Path

# We will import the logic from manage_skills once it exists.
# For now, we define the expected behavior through tests.


class TestSkillManager(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory for testing
        self.test_dir = tempfile.mkdtemp()
        self.local_dir = Path(self.test_dir) / "local"
        self.skills_dir = Path(self.test_dir) / "skills"

        self.local_dir.mkdir()
        self.skills_dir.mkdir()

        # Setup dummy repositories
        self.repo_a = self.local_dir / "repo-a"
        self.repo_b = self.local_dir / "repo-b"
        self.repo_a.mkdir()
        self.repo_b.mkdir()

        # Create some skills
        self.create_skill(self.repo_a / "skill-1", "Skill 1 from A", "engineering")
        self.create_skill(self.repo_b / "skill-2", "Skill 2 from B", "marketing")
        self.create_skill(self.repo_b / "skill-1", "Skill 1 from B (collision)", "engineering")

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def create_skill(self, path, description, category):
        path.mkdir(parents=True)
        skill_md = path / "SKILL.md"
        content = f"---\nname: {path.name}\ndescription: {description}\ncategory: {category}\n---\n# {path.name}\nBody"
        skill_md.write_text(content)

    def test_discovery(self):
        """Test that all skills are found across multiple repos."""
        from manage_skills import SkillScanner

        scanner = SkillScanner(self.local_dir)
        skills = scanner.scan()

        # Should find 3 skills (2 unique names, 1 collision)
        self.assertEqual(len(skills), 3)
        names = [s["name"] for s in skills]
        self.assertIn("skill-1", names)
        self.assertIn("skill-2", names)

    def test_collision_resolution(self):
        """Test that collisions are handled by namespacing or priority."""
        from manage_skills import SkillSync

        sync = SkillSync(self.local_dir, self.skills_dir)
        sync.run()

        # Check if skills directory has symlinks
        # skill-1 exists in both A and B.
        # By default, we expect namespacing: repo-a/skill-1 and repo-b/skill-1
        # OR a priority system. Let's assume namespacing for safety as per plan.

        all_skills = list(self.skills_dir.glob("**/SKILL.md"))
        # We expect at least the namespaced versions if collision occurred
        skill_paths = [str(p.relative_to(self.skills_dir)) for p in all_skills]

        self.assertTrue(any("repo-a-skill-1" in p for p in skill_paths))
        self.assertTrue(any("repo-b-skill-1" in p for p in skill_paths))
        self.assertTrue(any("skill-2" in p for p in skill_paths))

    def test_index_generation(self):
        """Test that INDEX.md and index.json are generated correctly."""
        from manage_skills import SkillSync

        sync = SkillSync(self.local_dir, self.skills_dir)
        sync.run()

        index_json = self.skills_dir / "index.json"
        index_md = self.skills_dir / "INDEX.md"

        self.assertTrue(index_json.exists())
        self.assertTrue(index_md.exists())

        with open(index_json) as f:
            data = json.load(f)
            self.assertGreaterEqual(data["total_skills"], 3)


if __name__ == "__main__":
    unittest.main()
