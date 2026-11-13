"""Advanced FIA Ext Veh contracts; not engine execution."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODE = Path("Prefabs") / "MP" / "Modes" / "InsurgencyAdvanced" / "GameMode_InsurgencyAdvanced.et"
ADVANCED_FIA = ROOT.parent / "Insurgency Advanced FIA"
VEHICLE_LISTS = {"m_aLightVehicles", "m_aHeavyVehicles"}


class AdvancedFIAExtVeh(unittest.TestCase):
    def test_defines_only_the_vehicle_lists_so_nothing_from_advanced_fia_is_repeated(self):
        text = (ROOT / MODE).read_text()
        self.assertEqual(re.findall(r'^  (\w+) "', text, re.M), ["INF_PrefabManagerComponent"])
        self.assertEqual(set(re.findall(r"^   (m_\w+) ", text, re.M)), VEHICLE_LISTS)

    def test_same_resource_and_ids_as_the_advanced_prefab(self):
        text = (ROOT / MODE).read_text()
        parent = (ADVANCED_FIA / MODE).read_text()
        self.assertEqual((ROOT / Path(str(MODE) + ".meta")).read_text(),
                         (ADVANCED_FIA / Path(str(MODE) + ".meta")).read_text())
        self.assertEqual(re.search(r'^ ID "(\w+)"', text, re.M).group(1), re.search(r'^ ID "(\w+)"', parent, re.M).group(1))
        ident = re.search(r'INF_PrefabManagerComponent "(\{[0-9A-F]{16}\})"', text).group(1)
        self.assertIn('INF_PrefabManagerComponent "' + ident + '"', parent)

    def test_no_vehicle_is_both_light_and_heavy(self):
        text = (ROOT / MODE).read_text()

        def guids(name):
            return re.findall(r'"(\{[0-9A-F]{16}\})', re.search(r"\n   " + name + r" \{\n(.*?)\n   \}", text, re.S).group(1))
        light, heavy = guids("m_aLightVehicles"), guids("m_aHeavyVehicles")
        self.assertTrue(light and heavy)
        self.assertEqual(len(light + heavy), len(set(light + heavy)))


if __name__ == "__main__":
    unittest.main()
