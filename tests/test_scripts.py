"""Pure-function tests for the helper scripts (no sips/osascript needed)."""

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ltc = load("local_time_context")
route = load("plan_route_rhythm")
collect = load("collect_wallpaper_candidates")
apply_ = load("apply_macos_wallpaper")


class TimeBandTest(unittest.TestCase):
    def test_boundaries(self):
        self.assertIn("late night", ltc.time_band(4, 59))
        self.assertIn("morning opening", ltc.time_band(5, 0))
        self.assertIn("late morning", ltc.time_band(8, 30))
        self.assertIn("afternoon", ltc.time_band(14, 30))
        self.assertIn("golden hour", ltc.time_band(17, 30))
        self.assertIn("late night", ltc.time_band(23, 30))


class PlannedBeatsTest(unittest.TestCase):
    def test_frame_count_and_numbering(self):
        plan = route.planned_beats(5, None)
        self.assertEqual(len(plan), 5)
        self.assertEqual([b["frame"] for b in plan], [1, 2, 3, 4, 5])

    def test_ends_fixed_with_seed(self):
        plan = route.planned_beats(8, "abc")
        self.assertEqual(plan[0]["scene_type"], route.BEATS[0]["scene_type"])
        self.assertEqual(plan[-1]["scene_type"], route.BEATS[-1]["scene_type"])

    def test_seed_is_deterministic(self):
        a = [b["scene_type"] for b in route.planned_beats(8, "seed")]
        b = [b["scene_type"] for b in route.planned_beats(8, "seed")]
        self.assertEqual(a, b)


class ScoreTest(unittest.TestCase):
    def test_missing_keys_count_as_zero(self):
        entry = {"score_self": {"a": 3, "b": 4}}
        self.assertEqual(collect.score(entry, ["a", "b", "c"]), 7)
        self.assertEqual(collect.score({}, ["a"]), 0)


class SelectCandidateTest(unittest.TestCase):
    def test_next_cycles(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            cands = [tmp / "a.png", tmp / "b.png", tmp / "c.png"]
            state = tmp / "state.json"
            self.assertEqual(apply_.select_candidate(cands, "next", state), cands[0])
            state.write_text(json.dumps({"last_path": str(cands[0])}), encoding="utf-8")
            self.assertEqual(apply_.select_candidate(cands, "next", state), cands[1])
            state.write_text(json.dumps({"last_path": str(cands[2])}), encoding="utf-8")
            self.assertEqual(apply_.select_candidate(cands, "next", state), cands[0])

    def test_empty_raises(self):
        with self.assertRaises(SystemExit):
            apply_.select_candidate([], "next", Path("unused.json"))


class EntryPathTest(unittest.TestCase):
    def test_prefers_filename_beside_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            (tmp / "x.png").write_bytes(b"x")
            manifest = tmp / "m.jsonl"
            entry = {"filename": "x.png", "ref": "/elsewhere/y.png"}
            self.assertEqual(apply_.entry_path(entry, manifest), tmp / "x.png")

    def test_falls_back_to_ref(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest = Path(tmp) / "m.jsonl"
            entry = {"filename": "missing.png", "ref": "/elsewhere/y.png"}
            self.assertEqual(apply_.entry_path(entry, manifest), Path("/elsewhere/y.png"))


class AppleScriptTest(unittest.TestCase):
    def test_escapes_quotes_and_backslashes(self):
        script = apply_.applescript_for(Path('/tmp/a"b\\c.png'))
        self.assertIn('a\\"b\\\\c.png', script)


if __name__ == "__main__":
    unittest.main()
