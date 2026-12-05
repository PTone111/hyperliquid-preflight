"""Offline checks run in CI: no network, no payments."""
import ast, json, pathlib, re, unittest
ROOT = pathlib.Path(__file__).resolve().parent.parent

class RepoChecks(unittest.TestCase):
    def test_skill_frontmatter(self):
        t = (ROOT / "skill/hyperliquid-preflight/SKILL.md").read_text()
        m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", t)
        self.assertTrue(m); self.assertEqual(m.group(1), "hyperliquid-preflight"); self.assertLess(len(m.group(2)), 1024)

    def test_python_files_parse(self):
        for f in ["examples/check_then_trade.py", "data/weekend_backtest.py"]:
            ast.parse((ROOT / f).read_text(), f)

    def test_market_spec(self):
        spec = json.loads((ROOT / "data/xyz_spec.json").read_text())
        self.assertGreaterEqual(len(spec["markets"]), 50)
        for name in ["xyz:NVDA", "xyz:TSLA"]:
            m = spec["markets"][name]; self.assertGreater(m["max_leverage"], 0); self.assertGreater(m["discovery_bound_pct"], 0)

if __name__ == "__main__": unittest.main()
