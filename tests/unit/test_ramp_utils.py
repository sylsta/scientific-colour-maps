#! python3  # noqa: E265

"""Comparison of color ramps and the shipped colour map files (no QGIS needed)."""

import importlib.util
import unittest
import xml.etree.ElementTree as ET  # noqa: S405 - trusted files of the repository, tests only
from pathlib import Path

PLUGIN = Path(__file__).parents[2] / "scientific_color_maps"
COLOR_MAPS_DIR = PLUGIN / "resources" / "ScientificColourMaps9"

# loaded from its file: importing the package would need QGIS
_spec = importlib.util.spec_from_file_location("ramp_utils", PLUGIN / "toolbelt" / "ramp_utils.py")
ramp_utils = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ramp_utils)


class FakeColor:
    def __init__(self, r, g, b, a=255):
        self._rgba = (r, g, b, a)

    def red(self):
        return self._rgba[0]

    def green(self):
        return self._rgba[1]

    def blue(self):
        return self._rgba[2]

    def alpha(self):
        return self._rgba[3]


class FakeStop:
    def __init__(self, offset, color):
        self.offset = offset
        self.color = color


class FakeGradient:
    """Stands for QgsGradientColorRamp."""

    def __init__(self, color1, color2, stops, discrete=False):
        self._color1, self._color2, self._stops, self._discrete = color1, color2, stops, discrete

    def type(self):
        return "gradient"

    def color1(self):
        return FakeColor(*self._color1)

    def color2(self):
        return FakeColor(*self._color2)

    def isDiscrete(self):
        return self._discrete

    def setDiscrete(self, discrete):
        self._discrete = discrete

    def stops(self):
        return [FakeStop(offset, FakeColor(*color)) for offset, color in self._stops]


class FakeOtherRamp:
    """Stands for a non-gradient ramp (random, preset...)."""

    def __init__(self, props):
        self._props = props

    def type(self):
        return "random"

    def properties(self):
        return self._props


def ramp_from_xml(path: Path) -> FakeGradient:
    """Gradient ramp of a *_QGIS.xml file, read as QgsGradientColorRamp.create() does."""
    element = ET.parse(path).getroot().find("colorramps/colorramp")  # noqa: S314
    props = {prop.get("k"): prop.get("v") for prop in element.findall("prop")}

    def color(text):
        return tuple(int(part) for part in text.split(",")[:4])

    stops = []
    for stop in filter(None, props.get("stops", "").split(":")):
        offset, rgba = stop.split(";")
        stops.append((float(offset), color(rgba)))
    return FakeGradient(color(props["color1"]), color(props["color2"]), stops, props["discrete"] == "1")


class TestRampSignature(unittest.TestCase):
    def test_same_colours(self):
        """Offsets that only differ in their last digits are the same ramp."""
        a = FakeGradient((1, 2, 3), (4, 5, 6), [(0.0039216, (7, 8, 9))])
        b = FakeGradient((1, 2, 3), (4, 5, 6), [(0.00392156862745098, (7, 8, 9))])
        self.assertTrue(ramp_utils.same_ramp(a, b))

    def test_different_colours(self):
        a = FakeGradient((1, 2, 3), (4, 5, 6), [(0.5, (7, 8, 9))])
        for b in (
            FakeGradient((1, 2, 3), (4, 5, 6), [(0.5, (7, 8, 10))]),  # a stop colour
            FakeGradient((1, 2, 3), (4, 5, 7), [(0.5, (7, 8, 9))]),  # an end colour
            FakeGradient((1, 2, 3), (4, 5, 6), [(0.6, (7, 8, 9))]),  # a stop offset
            FakeGradient((1, 2, 3), (4, 5, 6), [(0.5, (7, 8, 9))], discrete=True),
            FakeGradient((1, 2, 3), (4, 5, 6), [(0.5, (7, 8, 9)), (0.7, (1, 1, 1))]),
        ):
            self.assertFalse(ramp_utils.same_ramp(a, b))

    def test_missing_ramp(self):
        a = FakeGradient((1, 2, 3), (4, 5, 6), [])
        self.assertFalse(ramp_utils.same_ramp(None, a))
        self.assertTrue(ramp_utils.same_ramp(None, None))

    def test_other_ramp_types(self):
        self.assertTrue(ramp_utils.same_ramp(FakeOtherRamp({"a": 1}), FakeOtherRamp({"a": "1"})))
        self.assertFalse(ramp_utils.same_ramp(FakeOtherRamp({"a": 1}), FakeOtherRamp({"a": 2})))
        self.assertFalse(ramp_utils.same_ramp(FakeOtherRamp({}), FakeGradient((0, 0, 0), (0, 0, 0), [])))


class TestCategoricalPalettes(unittest.TestCase):
    """The categorical palettes are installed as discrete ramps."""

    BATLOW = COLOR_MAPS_DIR / "batlow" / "batlow_QGIS.xml"
    BATLOW_S = COLOR_MAPS_DIR / "batlow" / "CategoricalPalettes" / "batlowS_QGIS.xml"

    def setUp(self):
        # read the files without QGIS
        self._load = ramp_utils.load_ramp_from_xml
        ramp_utils.load_ramp_from_xml = ramp_from_xml

    def tearDown(self):
        ramp_utils.load_ramp_from_xml = self._load

    def test_is_categorical(self):
        self.assertTrue(ramp_utils.is_categorical(self.BATLOW_S))
        self.assertFalse(ramp_utils.is_categorical(self.BATLOW))

    def test_files_are_continuous(self):
        """The files are left as Fabio Crameri wrote them."""
        self.assertFalse(ramp_from_xml(self.BATLOW_S).isDiscrete())

    def test_shipped_ramp(self):
        self.assertTrue(ramp_utils.load_shipped_ramp(self.BATLOW_S).isDiscrete())
        self.assertFalse(ramp_utils.load_shipped_ramp(self.BATLOW).isDiscrete())
        # a categorical palette installed continuous (up to 3.0.0) is an update
        self.assertFalse(
            ramp_utils.same_ramp(ramp_from_xml(self.BATLOW_S), ramp_utils.load_shipped_ramp(self.BATLOW_S))
        )


class TestShippedColourMaps(unittest.TestCase):
    """The files of Scientific colour maps 9 as the dialog reads them."""

    def setUp(self):
        self.files = sorted(COLOR_MAPS_DIR.glob("*/*QGIS.xml")) + sorted(
            COLOR_MAPS_DIR.glob("*/CategoricalPalettes/*QGIS.xml")
        )

    def test_files(self):
        self.assertGreaterEqual(len(self.files), 60)
        names = {path.name[: -len("_QGIS.xml")] for path in self.files}
        self.assertTrue({"batlow", "batlowO", "delphi", "ston", "vik"} <= names)
        self.assertNotIn("naviaW", names)  # removed in version 9

    def test_one_gradient_named_as_the_file(self):
        for path in self.files:
            with self.subTest(path.name):
                ramps = ET.parse(path).getroot().findall("colorramps/colorramp")  # noqa: S314
                self.assertEqual(len(ramps), 1)
                self.assertEqual(ramps[0].get("type"), "gradient")
                self.assertEqual(ramps[0].get("name"), path.name[: -len("_QGIS.xml")])
                self.assertGreater(len(ramp_from_xml(path).stops()), 10)

    def test_each_file_its_own_ramp(self):
        """A ramp is the same as itself, and different from every other colour map."""
        signatures = [ramp_utils.ramp_signature(ramp_from_xml(path)) for path in self.files]
        self.assertEqual(len(set(signatures)), len(signatures))
        self.assertTrue(ramp_utils.same_ramp(ramp_from_xml(self.files[0]), ramp_from_xml(self.files[0])))


if __name__ == "__main__":
    unittest.main()
