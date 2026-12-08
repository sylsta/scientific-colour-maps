#! python3  # noqa: E265

"""
Read the color ramp of a Scientific colour maps XML file and compare it with
the color ramp installed in the user's style.

The XML files hold a single gradient color ramp, named as the file
(batlow_QGIS.xml: "batlow"). They are read with QDomDocument and
QgsSymbolLayerUtils, as QgsStyle.importXml() does.

The categorical palettes (CategoricalPalettes folders) are lists of distinct
colours, but their files declare a continuous gradient: QGIS would then blend
neighbouring colours into colours that are not in the palette. The plugin
installs them as discrete ramps (load_shipped_ramp), the files are left as is.
"""

# standard
from pathlib import Path


def load_ramp_from_xml(file_path):
    """Return the color ramp of a QGIS style XML file, or None if it cannot be read.

    :param file_path: path of a *_QGIS.xml file
    :return: QgsColorRamp (owned by the caller) or None
    """
    # PyQGIS is imported here so that ramp_signature() can be tested without QGIS
    from qgis.core import QgsSymbolLayerUtils
    from qgis.PyQt.QtXml import QDomDocument

    try:
        data = Path(file_path).read_bytes()
    except OSError:
        return None

    doc = QDomDocument()
    doc.setContent(data)  # returns a bool (PyQt5) or a result object (PyQt6): checked below
    element = doc.documentElement().firstChildElement("colorramps").firstChildElement("colorramp")
    if element.isNull():
        return None
    return QgsSymbolLayerUtils.loadColorRamp(element)


def is_categorical(file_path) -> bool:
    """True for the file of a categorical palette (in a CategoricalPalettes folder)."""
    return Path(file_path).parent.name == "CategoricalPalettes"


def load_shipped_ramp(file_path):
    """Return the color ramp the plugin installs from a colour map file, or None.

    The ramp of the file, made discrete for a categorical palette: each value
    then takes one of the colours of the palette, never a blend of two.

    :param file_path: path of a *_QGIS.xml file
    :return: QgsColorRamp (owned by the caller) or None
    """
    ramp = load_ramp_from_xml(file_path)
    if ramp is not None and is_categorical(file_path) and hasattr(ramp, "setDiscrete"):
        ramp.setDiscrete(True)
    return ramp


def _rgba(color) -> tuple:
    """8-bit (red, green, blue, alpha) of a QColor."""
    return (color.red(), color.green(), color.blue(), color.alpha())


def ramp_signature(ramp):
    """What makes two color ramps look the same, as a comparable value.

    Gradient ramps are compared on their colours and stops, offsets rounded:
    reading and saving a ramp may change the last digits of an offset, or the
    way a colour is written, without changing the ramp.

    :param ramp: QgsColorRamp or None
    :return: hashable value, None for no ramp
    """
    if ramp is None:
        return None
    if hasattr(ramp, "stops") and hasattr(ramp, "color1"):  # QgsGradientColorRamp
        return (
            ramp.type(),
            _rgba(ramp.color1()),
            _rgba(ramp.color2()),
            bool(ramp.isDiscrete()),
            tuple((round(stop.offset, 5), _rgba(stop.color)) for stop in ramp.stops()),
        )
    return (ramp.type(), tuple(sorted((str(k), str(v)) for k, v in ramp.properties().items())))


def same_ramp(ramp_a, ramp_b) -> bool:
    """True if both color ramps look the same (see ramp_signature)."""
    return ramp_signature(ramp_a) == ramp_signature(ramp_b)
