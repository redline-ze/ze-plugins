"""Tests for audit_missing.py false positives (env_sprite .spr paths, skybox LDR/HDR pairs).

Run:  python3 -I tools/test_audit_missing.py
"""
import importlib.util
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
_spec = importlib.util.spec_from_file_location("audit_missing", HERE / "audit_missing.py")
am = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(am)
P = am.P


class SpriteMaterialTests(unittest.TestCase):
    def test_env_sprite_spr_model_maps_to_vmt(self):
        ents = [[("classname", "env_sprite"), ("model", "sprites/glow01.spr")],
                [("classname", "env_sprite"), ("model", "materials/Sprites/Light_Glow02.spr")],
                [("classname", "env_glow"), ("model", "sprites/blueglow1.vmt")]]
        _, mats, _ = P.collect_entity_assets(ents)
        self.assertIn("materials/sprites/glow01.vmt", mats)
        self.assertIn("materials/sprites/light_glow02.vmt", mats)
        self.assertIn("materials/sprites/blueglow1.vmt", mats)
        self.assertFalse(any(".spr" in m for m in mats), mats)


class SkyboxPairTests(unittest.TestCase):
    ENTS = [[("classname", "worldspawn"), ("skyname", "sky_day01_01")]]

    def test_ldr_only_is_enough(self):
        have = lambda p: p.startswith("materials/skybox/sky_day01_01") and "_hdr" not in p
        self.assertEqual(am.missing_materials(set(), have, am.sky_face_pairs(self.ENTS)), [])

    def test_hdr_only_is_enough(self):
        have = lambda p: "_hdr" in p
        self.assertEqual(am.missing_materials(set(), have, am.sky_face_pairs(self.ENTS)), [])

    def test_face_missing_both_is_reported_once(self):
        have = lambda p: not p.endswith("bk.vmt")
        got = am.missing_materials(set(), have, am.sky_face_pairs(self.ENTS))
        self.assertEqual(got, ["materials/skybox/sky_day01_01bk.vmt"])

    def test_sky_materials_from_collect_are_not_double_reported(self):
        _, mats, _ = P.collect_entity_assets(self.ENTS)
        have = lambda p: "_hdr" not in p          # HDR set absent, LDR present
        self.assertEqual(am.missing_materials(mats, have, am.sky_face_pairs(self.ENTS)), [])

    def test_other_materials_still_reported(self):
        have = lambda p: False
        got = am.missing_materials({"materials/brick/wall"}, have, [])
        self.assertEqual(got, ["materials/brick/wall.vmt"])


if __name__ == "__main__":
    unittest.main()
