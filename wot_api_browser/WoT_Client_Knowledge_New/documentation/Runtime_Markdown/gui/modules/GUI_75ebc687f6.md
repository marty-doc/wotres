# GUI

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/GUI
- **Objects:** 350
- **Updated:** 2026-12-02 10:56:51

## Objects

### GUI

- Type: module
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 79, 
  "attribute_names": [
    "AABB", 
    "Attachment", 
    "ClipShader", 
    "ColourShader", 
    "Flash", 
    "FlashText", 
    "Frame2", 
    "GUIComponentColour", 
    "GUIComponentPosition", 
    "GUIComponentSize", 
    "GUIShader", 
    "InputCursor", 
    "MatrixShader", 
    "MouseCursor", 
    "Simple", 
    "SimpleGUI", 
    "Text", 
    "WGAbstractGunMarkerDataProvider", 
    "WGAimFlash", 
    "WGBinoculars", 
    "WGCrosshairFlash", 
    "WGDirectionIndicatorFlash", 
    "WGGunMarkerDataProvider", 
    "WGHangarVehicleMarker", 
    "WGHitIndicatorFlash", 
    "WGMarkerPositionController", 
    "WGMinimapFlashAS3", 
    "WGPredictionIndicatorFlash", 
    "WGPveMinimapGUIComponentAS3", 
    "WGSPGCrosshairFlash", 
    "WGSPGGunMarkerDataProvider", 
    "WGScrollingMinimapGUIComponentAS3", 
    "WGTankIndicatorFlash", 
    "WGTrajectoryDrawer", 
    "WGUIBackgroundBlur", 
    "WGUIOptimizer", 
    "WGVehicleCustomizationAnchors", 
    "WGVehicleMagneticAimMarkerMatrixProvider", 
    "WGVehicleMarkerMP", 
    "WGVehicleMarkersCanvasFlashAS3", 
    "WGVehicleMarkersMatrixProvider", 
    "Window", 
    "WorldToClipMP", 
    "WulfFlashComponent", 
    "addRoot", 
    "delRoot", 
    "enableBackgroundBlurFeature", 
    "enableBlurDirection", 
    "enableMarkerDebugDraw", 
    "handleAxisEvent", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "load", 
    "mcursor", 
    "printRoots", 
    "reSort", 
    "roots", 
    "screenResolution", 
    "setBackgroundBlurApplianceType", 
    "setBackgroundBlurType", 
    "setBlurAlphaParams", 
    "setBlurCenter", 
    "setBlurDispatches", 
    "setBlurIntensity", 
    "setBlurMipsCount", 
    "setBlurParams", 
    "setDragDistance", 
    "setHorizontalBlurAlphas", 
    "setHorizontalBlurParams", 
    "setRadialApplianceBlurRadius", 
    "setResolutionOverride", 
    "setVerticalBlurAlphas", 
    "setVerticalBlurParams", 
    "switchArmorInspectorCursor", 
    "syncMousePosition", 
    "wg_setGlyphCacheParams"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.AABB

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "absoluteSubspace", 
    "alwaysDisplayChildren", 
    "clipSpaceSource", 
    "clipToBox", 
    "offsetSubspace", 
    "source"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.AABB.absoluteSubspace

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.AABB"
}

**Additional Topics:** Equipment and Consumables

### GUI.AABB.alwaysDisplayChildren

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.AABB"
}

**Additional Topics:** Equipment and Consumables

### GUI.AABB.clipSpaceSource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.AABB"
}

**Additional Topics:** Equipment and Consumables

### GUI.AABB.clipToBox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.AABB"
}

**Additional Topics:** Equipment and Consumables

### GUI.AABB.offsetSubspace

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.AABB"
}

**Additional Topics:** Equipment and Consumables

### GUI.AABB.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.AABB"
}

**Additional Topics:** Equipment and Consumables

### GUI.Attachment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "component", 
    "faceCamera"
  ], 
  "bases": [
    "BigWorld.PyAttachment"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.Attachment.component

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Attachment"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.Attachment.faceCamera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Attachment"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### GUI.ClipShader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CLIP_DOWN", 
    "CLIP_LEFT", 
    "CLIP_RIGHT", 
    "CLIP_UP", 
    "Mode", 
    "currentValue", 
    "delay", 
    "dynElement", 
    "dynValue", 
    "mode", 
    "reset", 
    "slant", 
    "speed", 
    "value"
  ], 
  "bases": [
    "GUI.GUIShader"
  ]
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ClipShader.Mode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  CLIP_RIGHT

  CLIP_DOWN

  CLIP_UP

  CLIP_LEFT

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.ClipShader"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Graphics and Rendering

### GUI.ClipShader.currentValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.ClipShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ClipShader.delay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Timers and Scheduling

### GUI.ClipShader.dynElement

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ClipShader.dynValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ClipShader.mode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Graphics and Rendering

### GUI.ClipShader.reset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reset(self: GUI.ClipShader) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.ClipShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ClipShader.slant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ClipShader.speed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Vehicle Physics and Movement

### GUI.ClipShader.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ColourShader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "colourProvider", 
    "currentValue", 
    "end", 
    "middle", 
    "reset", 
    "start", 
    "value"
  ], 
  "bases": [
    "GUI.GUIShader"
  ]
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ColourShader.colourProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ColourShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ColourShader.currentValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.ColourShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ColourShader.end

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ColourShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ColourShader.middle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ColourShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ColourShader.reset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reset(self: GUI.ColourShader) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.ColourShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ColourShader.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ColourShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.ColourShader.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ColourShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.Flash

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "movie", 
    "moviePath", 
    "wg_inputKeyMode"
  ], 
  "bases": [
    "GUI.Simple"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.Flash.movie

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.Flash"
}

**Additional Topics:** Equipment and Consumables

### GUI.Flash.moviePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.Flash"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### GUI.Flash.wg_inputKeyMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Flash"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### GUI.FlashText

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "explicitSize", 
    "font", 
    "fontSize", 
    "multiline", 
    "reset", 
    "stringDimensions", 
    "stringWidth", 
    "text", 
    "underline", 
    "wordWrap"
  ], 
  "bases": [
    "GUI.Simple"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.FlashText.explicitSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.FlashText.font

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

**Additional Topics:** Localization and Text, Equipment and Consumables

### GUI.FlashText.fontSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

**Additional Topics:** Localization and Text, Equipment and Consumables

### GUI.FlashText.multiline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.FlashText.reset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reset(self: GUI.FlashText) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.FlashText"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.FlashText.stringDimensions

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stringDimensions(self: GUI.FlashText, arg0: unicode) -> Tuple[int, int]

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.FlashText"
}

**Additional Topics:** Localization and Text, Equipment and Consumables

### GUI.FlashText.stringWidth

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stringWidth(self: GUI.FlashText, arg0: unicode) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.FlashText"
}

**Additional Topics:** Localization and Text, Equipment and Consumables

### GUI.FlashText.text

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.FlashText.underline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.FlashText.wordWrap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.Frame2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "GUI.Simple"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.GUIComponentColour

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "tuple", 
    "w", 
    "x", 
    "y", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: GUI.GUIComponentColour, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### GUI.GUIComponentColour.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: GUI.GUIComponentColour, arg0: Vector4) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Controls and Input

### GUI.GUIComponentColour.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: GUI.GUIComponentColour, arg0: Vector4) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Controls and Input

### GUI.GUIComponentColour.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: GUI.GUIComponentColour, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### GUI.GUIComponentColour.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: GUI.GUIComponentColour, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: GUI.GUIComponentColour, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: GUI.GUIComponentColour) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: GUI.GUIComponentColour) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: GUI.GUIComponentColour) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: GUI.GUIComponentColour, arg0: float) -> Vector4

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: GUI.GUIComponentColour, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: GUI.GUIComponentColour, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: GUI.GUIComponentColour, arg0: Vector4) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: GUI.GUIComponentColour) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.w

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentColour.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentColour"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### GUI.GUIComponentSize.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Controls and Input

### GUI.GUIComponentSize.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Controls and Input

### GUI.GUIComponentSize.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### GUI.GUIComponentSize.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: GUI.GUIComponentSize) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: GUI.GUIComponentSize) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: GUI.GUIComponentSize) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: GUI.GUIComponentSize, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: GUI.GUIComponentSize, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: GUI.GUIComponentSize, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: GUI.GUIComponentSize, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: GUI.GUIComponentSize) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIComponentSize.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### GUI.GUIShader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.InputCursor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### GUI.MatrixShader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "blend", 
    "eta", 
    "reset", 
    "target", 
    "wg_targetUpdating"
  ], 
  "bases": [
    "GUI.GUIShader"
  ]
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.MatrixShader.blend

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MatrixShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.MatrixShader.eta

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MatrixShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.MatrixShader.reset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reset(self: GUI.MatrixShader) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.MatrixShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.MatrixShader.target

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MatrixShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.MatrixShader.wg_targetUpdating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MatrixShader"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.MouseCursor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "active", 
    "clipped", 
    "dynamic", 
    "hotSpot", 
    "inFocus", 
    "inWindow", 
    "position", 
    "shape", 
    "visible"
  ], 
  "bases": [
    "GUI.InputCursor"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### GUI.MouseCursor.active

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.MouseCursor"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### GUI.MouseCursor.clipped

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MouseCursor"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### GUI.MouseCursor.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MouseCursor"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### GUI.MouseCursor.hotSpot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MouseCursor"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### GUI.MouseCursor.inFocus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.MouseCursor"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### GUI.MouseCursor.inWindow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.MouseCursor"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### GUI.MouseCursor.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MouseCursor"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### GUI.MouseCursor.shape

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MouseCursor"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### GUI.MouseCursor.visible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MouseCursor"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### GUI.Simple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 81, 
  "attribute_names": [
    "ADD", 
    "ADD_SIGNED", 
    "ALPHA_TEST", 
    "BLEND", 
    "BLEND2X", 
    "BLEND_COLOUR", 
    "BLEND_INVERSE_ALPHA", 
    "BLEND_INVERSE_COLOUR", 
    "BOTTOM", 
    "CENTER", 
    "CLIP", 
    "LEFT", 
    "LEGACY", 
    "LINEAR", 
    "MODULATE2X", 
    "NONE", 
    "PIXEL", 
    "POINT", 
    "RIGHT", 
    "SOLID", 
    "TOP", 
    "addChild", 
    "addShader", 
    "angle", 
    "children", 
    "colour", 
    "crossFocus", 
    "delChild", 
    "delShader", 
    "dragFocus", 
    "drawWithRestrictedViewPort", 
    "dropFocus", 
    "eFilterType", 
    "eHAnchor", 
    "eMaterialFX", 
    "ePositionMode", 
    "eSizeMode", 
    "eVAnchor", 
    "filterType", 
    "flip", 
    "focus", 
    "handleAxisEvent", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "hasChild", 
    "height", 
    "heightMode", 
    "heightRelative", 
    "hitTest", 
    "horizontalAnchor", 
    "horizontalPositionMode", 
    "localToScreen", 
    "materialFX", 
    "mouseButtonFocus", 
    "moveFocus", 
    "parent", 
    "pixelSnap", 
    "position", 
    "reSort", 
    "save", 
    "screenToLocal", 
    "script", 
    "shaders", 
    "size", 
    "textureName", 
    "tileHeight", 
    "tileWidth", 
    "tiled", 
    "verticalAnchor", 
    "verticalPositionMode", 
    "visible", 
    "visibleInAppFocusOnly", 
    "width", 
    "widthMode", 
    "widthRelative"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.addChild

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addChild(self: GUI.Simple, object: BW::ScriptObject, name: Optional[unicode] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.Simple.angle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.children

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.colour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.crossFocus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.delChild

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

delChild(self: GUI.Simple, arg0: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.delShader

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

delShader(self: GUI.Simple, arg0: Union[GUI.GUIShader, unicode]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Graphics and Rendering

### GUI.Simple.dragFocus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.drawWithRestrictedViewPort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.dropFocus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.eFilterType

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  LINEAR

  NONE

  POINT

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.eHAnchor

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  CENTER

  RIGHT

  LEFT

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.eMaterialFX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  ADD

  BLEND_INVERSE_COLOUR

  BLEND2X

  MODULATE2X

  ALPHA_TEST

  SOLID

  BLEND

  BLEND_COLOUR

  BLEND_INVERSE_ALPHA

  ADD_SIGNED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.Simple.ePositionMode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  PIXEL

  CLIP

  LEGACY

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### GUI.Simple.eSizeMode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  PIXEL

  CLIP

  LEGACY

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### GUI.Simple.eVAnchor

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  CENTER

  TOP

  BOTTOM

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.filterType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.focus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.handleAxisEvent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleAxisEvent(self: GUI.Simple, arg0: AxisEvent) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### GUI.Simple.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleKeyEvent(self: GUI.Simple, arg0: KeyEvent) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### GUI.Simple.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMouseEvent(self: GUI.Simple, arg0: MouseEvent) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### GUI.Simple.hasChild

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

hasChild(self: GUI.Simple, arg0: GUI.Simple, arg1: bool) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.height

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.heightMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### GUI.Simple.heightRelative

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.hitTest

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

hitTest(self: GUI.Simple, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.horizontalAnchor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.horizontalPositionMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### GUI.Simple.localToScreen

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

localToScreen(self: GUI.Simple, arg0: Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.mouseButtonFocus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### GUI.Simple.moveFocus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.pixelSnap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.reSort

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reSort(self: GUI.Simple) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.save

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

save(self: GUI.Simple, arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.Simple.screenToLocal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

screenToLocal(self: GUI.Simple, arg0: Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.script

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.shaders

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### GUI.Simple.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.textureName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Graphics and Rendering

### GUI.Simple.tileHeight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.tiled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.verticalAnchor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.verticalPositionMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### GUI.Simple.visible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.visibleInAppFocusOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.width

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.Simple.widthMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### GUI.Simple.widthRelative

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

**Additional Topics:** Equipment and Consumables

### GUI.SimpleGUI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.Text

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "colourFormatting", 
    "explicitSize", 
    "font", 
    "multiline", 
    "reset", 
    "stringDimensions", 
    "stringWidth", 
    "text"
  ], 
  "bases": [
    "GUI.Simple"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.Text.colourFormatting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Text"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.Text.explicitSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Text"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.Text.font

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Text"
}

**Additional Topics:** Localization and Text, Equipment and Consumables

### GUI.Text.multiline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Text"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.Text.reset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reset(self: GUI.Text) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Text"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.Text.stringDimensions

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stringDimensions(self: GUI.Text, arg0: unicode) -> Tuple[int, int]

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Text"
}

**Additional Topics:** Localization and Text, Equipment and Consumables

### GUI.Text.stringWidth

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stringWidth(self: GUI.Text, arg0: unicode) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.Text"
}

**Additional Topics:** Localization and Text, Equipment and Consumables

### GUI.Text.text

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Text"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.WGAbstractGunMarkerDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "positionMatrixProvider", 
    "setStartSizes", 
    "sizeConstraint", 
    "updateSizes"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGAbstractGunMarkerDataProvider.positionMatrixProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGAbstractGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGAbstractGunMarkerDataProvider.setStartSizes

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setStartSizes(self: GUI.WGAbstractGunMarkerDataProvider, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGAbstractGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGAbstractGunMarkerDataProvider.sizeConstraint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGAbstractGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGAbstractGunMarkerDataProvider.updateSizes

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

updateSizes(self: GUI.WGAbstractGunMarkerDataProvider, arg0: float, arg1: float, arg2: float, arg3: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGAbstractGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGAimFlash

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "updateMarkerPos"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.WGAimFlash.updateMarkerPos

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

updateMarkerPos(self: GUI.WGAimFlash, arg0: Vector3, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGAimFlash"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### GUI.WGBinoculars

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getEnabled", 
    "resetTextures", 
    "setBackgroundTexture", 
    "setColorGradingTexture", 
    "setDistortionTexture", 
    "setEnableLensEffects", 
    "setEnabled", 
    "setMaskCenter", 
    "setParams"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.WGBinoculars.getEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getEnabled(self: GUI.WGBinoculars) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGBinoculars"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGBinoculars.resetTextures

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

resetTextures(self: GUI.WGBinoculars) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGBinoculars"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Graphics and Rendering

### GUI.WGBinoculars.setBackgroundTexture

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setBackgroundTexture(self: GUI.WGBinoculars, arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGBinoculars"
}

**Additional Topics:** Localization and Text, Equipment and Consumables, Graphics and Rendering

### GUI.WGBinoculars.setColorGradingTexture

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setColorGradingTexture(self: GUI.WGBinoculars, arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGBinoculars"
}

**Additional Topics:** Localization and Text, Equipment and Consumables, Graphics and Rendering

### GUI.WGBinoculars.setDistortionTexture

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setDistortionTexture(self: GUI.WGBinoculars, arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGBinoculars"
}

**Additional Topics:** Localization and Text, Equipment and Consumables, Graphics and Rendering

### GUI.WGBinoculars.setEnableLensEffects

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setEnableLensEffects(self: GUI.WGBinoculars, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGBinoculars"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### GUI.WGBinoculars.setEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setEnabled(self: GUI.WGBinoculars, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGBinoculars"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGBinoculars.setMaskCenter

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMaskCenter(self: GUI.WGBinoculars, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGBinoculars"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGBinoculars.setParams

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setParams(self: GUI.WGBinoculars, arg0: float, arg1: float, arg2: float, arg3: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGBinoculars"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGCrosshairFlash

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "clearDataProvider", 
    "setDataProvider"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### GUI.WGCrosshairFlash.clearDataProvider

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

clearDataProvider(self: GUI.WGCrosshairFlash) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGCrosshairFlash"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### GUI.WGCrosshairFlash.setDataProvider

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setDataProvider(self: GUI.WGCrosshairFlash, arg0: BW::ScaleformBW::WGGunMarkerDataProvider) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGCrosshairFlash"
}

**Additional Topics:** Aiming and Accuracy

### GUI.WGDirectionIndicatorFlash

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "position3D", 
    "relativeRadius", 
    "showAlways"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.WGDirectionIndicatorFlash.position3D

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGDirectionIndicatorFlash"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGDirectionIndicatorFlash.relativeRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGDirectionIndicatorFlash"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGDirectionIndicatorFlash.showAlways

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGDirectionIndicatorFlash"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGGunMarkerDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "GUI.WGAbstractGunMarkerDataProvider"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGHangarVehicleMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "markerSetActive", 
    "setMarker"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Hangar and Garage, Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGHangarVehicleMarker.markerSetActive

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

markerSetActive(self: GUI.WGHangarVehicleMarker, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGHangarVehicleMarker"
}

**Additional Topics:** Hangar and Garage, Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGHangarVehicleMarker.setMarker

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMarker(self: GUI.WGHangarVehicleMarker, arg0: _Scaleform.PyGFxDisplayObject, arg1: Math.MatrixProvider) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGHangarVehicleMarker"
}

**Additional Topics:** Hangar and Garage, Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGHitIndicatorFlash

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "invoke", 
    "offsetRotationElementsInDegree", 
    "setGlobalYaw", 
    "useInvertCameraView"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.WGHitIndicatorFlash.invoke

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invoke(self: GUI.WGHitIndicatorFlash, arg0: unicode, arg1: BW::ScriptObject) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGHitIndicatorFlash"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.WGHitIndicatorFlash.offsetRotationElementsInDegree

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

offsetRotationElementsInDegree(self: GUI.WGHitIndicatorFlash, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGHitIndicatorFlash"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGHitIndicatorFlash.setGlobalYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setGlobalYaw(self: GUI.WGHitIndicatorFlash, arg0: unicode, arg1: float) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGHitIndicatorFlash"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.WGHitIndicatorFlash.useInvertCameraView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGHitIndicatorFlash"
}

### GUI.WGMinimapFlashAS3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "addEntry", 
    "delEntry", 
    "entryInvoke", 
    "entrySetActive", 
    "entrySetMatrix", 
    "mapSize", 
    "moveEntry", 
    "setArenaBB", 
    "setBackground"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### GUI.WGMinimapFlashAS3.addEntry

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addEntry(self: GUI.WGMinimapFlashAS3, symbolName: unicode, containerName: unicode, matrix: Math.MatrixProvider = None, isActive: bool = False, bitMaskProps: int = 4294967295L) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGMinimapFlashAS3"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text

### GUI.WGMinimapFlashAS3.delEntry

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

delEntry(self: GUI.WGMinimapFlashAS3, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGMinimapFlashAS3"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### GUI.WGMinimapFlashAS3.entryInvoke

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

entryInvoke(self: GUI.WGMinimapFlashAS3, arg0: int, arg1: BW::ScriptObject) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGMinimapFlashAS3"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### GUI.WGMinimapFlashAS3.entrySetActive

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

entrySetActive(self: GUI.WGMinimapFlashAS3, arg0: int, arg1: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGMinimapFlashAS3"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### GUI.WGMinimapFlashAS3.entrySetMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

entrySetMatrix(self: GUI.WGMinimapFlashAS3, arg0: int, arg1: Math.MatrixProvider) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGMinimapFlashAS3"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### GUI.WGMinimapFlashAS3.mapSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGMinimapFlashAS3"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### GUI.WGMinimapFlashAS3.moveEntry

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

moveEntry(self: GUI.WGMinimapFlashAS3, arg0: int, arg1: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGMinimapFlashAS3"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text

### GUI.WGMinimapFlashAS3.setArenaBB

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setArenaBB(self: GUI.WGMinimapFlashAS3, arg0: Vector2, arg1: Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGMinimapFlashAS3"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### GUI.WGMinimapFlashAS3.setBackground

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setBackground(self: GUI.WGMinimapFlashAS3, arg0: BigWorld.ITextureProvider) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGMinimapFlashAS3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Battle Interface and HUD, Localization and Text

### GUI.WGPredictionIndicatorFlash

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "invoke", 
    "setGlobalYaw", 
    "useInvertCameraView"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.WGPredictionIndicatorFlash.invoke

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invoke(self: GUI.WGPredictionIndicatorFlash, arg0: unicode, arg1: BW::ScriptObject) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGPredictionIndicatorFlash"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.WGPredictionIndicatorFlash.setGlobalYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setGlobalYaw(self: GUI.WGPredictionIndicatorFlash, arg0: unicode, arg1: float) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGPredictionIndicatorFlash"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### GUI.WGPredictionIndicatorFlash.useInvertCameraView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGPredictionIndicatorFlash"
}

### GUI.WGPveMinimapGUIComponentAS3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "setAnimationParameters", 
    "setMinimapCenterEntry", 
    "setVisibleRect", 
    "setZoom"
  ], 
  "bases": [
    "GUI.WGMinimapFlashAS3"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### GUI.WGPveMinimapGUIComponentAS3.setAnimationParameters

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setAnimationParameters(self: GUI.WGPveMinimapGUIComponentAS3, arg0: float, arg1: float, arg2: float, arg3: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGPveMinimapGUIComponentAS3"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### GUI.WGPveMinimapGUIComponentAS3.setMinimapCenterEntry

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMinimapCenterEntry(self: GUI.WGPveMinimapGUIComponentAS3, entityID: int, time: float = -1.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGPveMinimapGUIComponentAS3"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Battle Interface and HUD

### GUI.WGPveMinimapGUIComponentAS3.setVisibleRect

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVisibleRect(self: GUI.WGPveMinimapGUIComponentAS3, bl: Vector2, tr: Vector2, time: float = -1.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGPveMinimapGUIComponentAS3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### GUI.WGPveMinimapGUIComponentAS3.setZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZoom(self: GUI.WGPveMinimapGUIComponentAS3, zoom: float, time: float = -1.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGPveMinimapGUIComponentAS3"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### GUI.WGSPGCrosshairFlash

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clearDataProvider", 
    "setDataProvider", 
    "setPointsBaseScale"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### GUI.WGSPGCrosshairFlash.clearDataProvider

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

clearDataProvider(self: GUI.WGSPGCrosshairFlash) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGSPGCrosshairFlash"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### GUI.WGSPGCrosshairFlash.setDataProvider

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setDataProvider(self: GUI.WGSPGCrosshairFlash, arg0: GUI.WGSPGGunMarkerDataProvider) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGSPGCrosshairFlash"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGSPGCrosshairFlash.setPointsBaseScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPointsBaseScale(self: GUI.WGSPGCrosshairFlash, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGSPGCrosshairFlash"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### GUI.WGSPGGunMarkerDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "enableSmoothFiltering", 
    "getPointsInside", 
    "maxTime", 
    "relaxTime", 
    "reset", 
    "serverTickLength", 
    "setRelaxTime", 
    "setupConicDispersion", 
    "setupFlatRadialDispersion", 
    "sizeScaleRate", 
    "update"
  ], 
  "bases": [
    "GUI.WGAbstractGunMarkerDataProvider"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGSPGGunMarkerDataProvider.enableSmoothFiltering

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGSPGGunMarkerDataProvider.getPointsInside

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getPointsInside(self: GUI.WGSPGGunMarkerDataProvider, arg0: List[Vector3]) -> BW::ScriptList

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGSPGGunMarkerDataProvider.maxTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGSPGGunMarkerDataProvider.relaxTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGSPGGunMarkerDataProvider.reset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reset(self: GUI.WGSPGGunMarkerDataProvider) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGSPGGunMarkerDataProvider.serverTickLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Equipment and Consumables, Battle Interface and HUD

### GUI.WGSPGGunMarkerDataProvider.setRelaxTime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRelaxTime(self: GUI.WGSPGGunMarkerDataProvider, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGSPGGunMarkerDataProvider.setupConicDispersion

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setupConicDispersion(self: GUI.WGSPGGunMarkerDataProvider, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGSPGGunMarkerDataProvider.setupFlatRadialDispersion

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setupFlatRadialDispersion(self: GUI.WGSPGGunMarkerDataProvider, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGSPGGunMarkerDataProvider.sizeScaleRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGSPGGunMarkerDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: GUI.WGSPGGunMarkerDataProvider, arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### GUI.WGScrollingMinimapGUIComponentAS3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "changeMinimapZoom", 
    "getCenterPosition", 
    "getVisualBound", 
    "mapSize", 
    "setEntryParameters", 
    "setMiniMinimapHighlightProps", 
    "setMinimapCenterEntry"
  ], 
  "bases": [
    "GUI.WGMinimapFlashAS3"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### GUI.WGScrollingMinimapGUIComponentAS3.changeMinimapZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

changeMinimapZoom(self: GUI.WGScrollingMinimapGUIComponentAS3, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### GUI.WGScrollingMinimapGUIComponentAS3.getCenterPosition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getCenterPosition(self: GUI.WGScrollingMinimapGUIComponentAS3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### GUI.WGScrollingMinimapGUIComponentAS3.getVisualBound

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVisualBound(self: GUI.WGScrollingMinimapGUIComponentAS3) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### GUI.WGScrollingMinimapGUIComponentAS3.mapSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### GUI.WGScrollingMinimapGUIComponentAS3.setEntryParameters

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setEntryParameters(self: GUI.WGScrollingMinimapGUIComponentAS3, arg0: int, arg1: bool, arg2: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### GUI.WGScrollingMinimapGUIComponentAS3.setMiniMinimapHighlightProps

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMiniMinimapHighlightProps(self: GUI.WGScrollingMinimapGUIComponentAS3, arg0: unicode, arg1: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Localization and Text

### GUI.WGScrollingMinimapGUIComponentAS3.setMinimapCenterEntry

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMinimapCenterEntry(self: GUI.WGScrollingMinimapGUIComponentAS3, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### GUI.WGTankIndicatorFlash

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "wg_hullMatProv", 
    "wg_turretMatProv", 
    "wg_turretYawConstraints"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### GUI.WGTankIndicatorFlash.wg_hullMatProv

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGTankIndicatorFlash"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### GUI.WGTankIndicatorFlash.wg_turretMatProv

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGTankIndicatorFlash"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns, Vehicles

### GUI.WGTankIndicatorFlash.wg_turretYawConstraints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGTankIndicatorFlash"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns, Vehicles

### GUI.WGTrajectoryDrawer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "setColors", 
    "setIgnoredIDs", 
    "setParams", 
    "setStrategicMode", 
    "update", 
    "visible"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### GUI.WGTrajectoryDrawer.setColors

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setColors(self: GUI.WGTrajectoryDrawer, arg0: Vector4, arg1: Vector4, arg2: Vector4) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGTrajectoryDrawer"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### GUI.WGTrajectoryDrawer.setIgnoredIDs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIgnoredIDs(self: GUI.WGTrajectoryDrawer, arg0: List[int]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGTrajectoryDrawer"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### GUI.WGTrajectoryDrawer.setParams

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setParams(self: GUI.WGTrajectoryDrawer, arg0: float, arg1: Vector3, arg2: Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGTrajectoryDrawer"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### GUI.WGTrajectoryDrawer.setStrategicMode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setStrategicMode(self: GUI.WGTrajectoryDrawer, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGTrajectoryDrawer"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables

### GUI.WGTrajectoryDrawer.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: GUI.WGTrajectoryDrawer, arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGTrajectoryDrawer"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### GUI.WGTrajectoryDrawer.visible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGTrajectoryDrawer"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### GUI.WGUIBackgroundBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "addRect", 
    "blendMask", 
    "blurRadius", 
    "enable", 
    "fadeTime", 
    "removeAllRects", 
    "removeRect"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIBackgroundBlur.addRect

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addRect(self: GUI.WGUIBackgroundBlur, arg0: int, arg1: Vector4) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGUIBackgroundBlur"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIBackgroundBlur.blendMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGUIBackgroundBlur"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIBackgroundBlur.blurRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGUIBackgroundBlur"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIBackgroundBlur.enable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGUIBackgroundBlur"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIBackgroundBlur.fadeTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGUIBackgroundBlur"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIBackgroundBlur.removeAllRects

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeAllRects(self: GUI.WGUIBackgroundBlur) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGUIBackgroundBlur"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIBackgroundBlur.removeRect

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeRect(self: GUI.WGUIBackgroundBlur, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGUIBackgroundBlur"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIOptimizer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getEnable", 
    "registerRect", 
    "setEnable", 
    "unregisterRect", 
    "unregisterRects", 
    "updateRect"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIOptimizer.getEnable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getEnable(self: GUI.WGUIOptimizer) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGUIOptimizer"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIOptimizer.registerRect

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

registerRect(self: GUI.WGUIOptimizer, arg0: int, arg1: Vector4) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGUIOptimizer"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIOptimizer.setEnable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setEnable(self: GUI.WGUIOptimizer, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGUIOptimizer"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIOptimizer.unregisterRect

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

unregisterRect(self: GUI.WGUIOptimizer, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGUIOptimizer"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIOptimizer.unregisterRects

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

unregisterRects(self: GUI.WGUIOptimizer) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGUIOptimizer"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGUIOptimizer.updateRect

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

updateRect(self: GUI.WGUIOptimizer, arg0: int, arg1: Vector4) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGUIOptimizer"
}

**Additional Topics:** Equipment and Consumables

### GUI.WGVehicleCustomizationAnchors

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addAnchor", 
    "attachMenuToAnchor", 
    "changeAnchorParams", 
    "delAnchor", 
    "displayLine", 
    "displayMenu", 
    "registerInscriptionController", 
    "resetCollisions", 
    "setAnchorShift", 
    "setCollisions", 
    "setInterfaceScale", 
    "setMainView", 
    "setMenuParams", 
    "updateAnchorPositionAndNormal"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### GUI.WGVehicleCustomizationAnchors.addAnchor

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addAnchor(self: GUI.WGVehicleCustomizationAnchors, position: Vector3, normal: Vector3, bottom: Vector3, size: float, displayObject: _Scaleform.PyGFxDisplayObject, isDisplayed: bool, isAutoScalable: bool = True, isCollidable: bool = False, isActive: bool = True) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### GUI.WGVehicleCustomizationAnchors.attachMenuToAnchor

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

attachMenuToAnchor(self: GUI.WGVehicleCustomizationAnchors, arg0: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### GUI.WGVehicleCustomizationAnchors.changeAnchorParams

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

changeAnchorParams(self: GUI.WGVehicleCustomizationAnchors, guid: int, isDisplayed: bool, isAutoScalable: bool, isCollidable: bool, isActive: bool = True) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### GUI.WGVehicleCustomizationAnchors.delAnchor

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

delAnchor(self: GUI.WGVehicleCustomizationAnchors, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### GUI.WGVehicleCustomizationAnchors.displayLine

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

displayLine(self: GUI.WGVehicleCustomizationAnchors, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### GUI.WGVehicleCustomizationAnchors.displayMenu

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

displayMenu(self: GUI.WGVehicleCustomizationAnchors, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### GUI.WGVehicleCustomizationAnchors.registerInscriptionController

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

registerInscriptionController(self: GUI.WGVehicleCustomizationAnchors, arg0: _Scaleform.PyGFxDisplayObject, arg1: _Scaleform.PyGFxDisplayObject) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### GUI.WGVehicleCustomizationAnchors.resetCollisions

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

resetCollisions(self: GUI.WGVehicleCustomizationAnchors) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### GUI.WGVehicleCustomizationAnchors.setAnchorShift

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setAnchorShift(self: GUI.WGVehicleCustomizationAnchors, arg0: int, arg1: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### GUI.WGVehicleCustomizationAnchors.setCollisions

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setCollisions(self: GUI.WGVehicleCustomizationAnchors, arg0: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### GUI.WGVehicleCustomizationAnchors.setInterfaceScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setInterfaceScale(self: GUI.WGVehicleCustomizationAnchors, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### GUI.WGVehicleCustomizationAnchors.setMainView

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMainView(self: GUI.WGVehicleCustomizationAnchors, arg0: _Scaleform.PyGFxDisplayObject) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

### GUI.WGVehicleCustomizationAnchors.setMenuParams

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMenuParams(self: GUI.WGVehicleCustomizationAnchors, arg0: _Scaleform.PyGFxDisplayObject, arg1: int, arg2: int, arg3: int, arg4: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### GUI.WGVehicleCustomizationAnchors.updateAnchorPositionAndNormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

updateAnchorPositionAndNormal(self: GUI.WGVehicleCustomizationAnchors, arg0: int, arg1: Vector3, arg2: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleCustomizationAnchors"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### GUI.WGVehicleMarkerMP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "clamp", 
    "clampMargin", 
    "clipOffset", 
    "constScale", 
    "observer", 
    "scaleRatio", 
    "startScaleAnimation", 
    "target"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkerMP.clamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkerMP.clampMargin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkerMP.clipOffset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkerMP.constScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkerMP.observer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

**Additional Topics:** Battle Interface and HUD, Client-Server Communication, Equipment and Consumables, Events and Handlers

### GUI.WGVehicleMarkerMP.scaleRatio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkerMP.startScaleAnimation

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

startScaleAnimation(self: GUI.WGVehicleMarkerMP, arg0: float, arg1: float, arg2: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkerMP"
}

**Additional Topics:** Battle Interface and HUD, Animation, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkerMP.target

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "activeCameraAimOffset", 
    "addMarker", 
    "delMarker", 
    "getAimedAtMarker", 
    "markerInvoke", 
    "markerSetActive", 
    "markerSetBoundCheckEnabled", 
    "markerSetCullPlanarEnabled", 
    "markerSetLocationOffset", 
    "markerSetMarkerObjectInFocus", 
    "markerSetMatrix", 
    "markerSetMinScale", 
    "markerSetRenderInfo", 
    "markerSetSticky", 
    "scaleProperties", 
    "setIsPivotAtCamera", 
    "setMetersLocalization", 
    "stickyMarkerRadiusScale", 
    "updateCameraAimOffset"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.activeCameraAimOffset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Camera and View, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.addMarker

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addMarker(self: GUI.WGVehicleMarkersCanvasFlashAS3, matrix: Math.MatrixProvider, flashMovieName: unicode, isActive: bool = False, markerType: int = 0) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Localization and Text, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.delMarker

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

delMarker(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.getAimedAtMarker

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getAimedAtMarker(self: GUI.WGVehicleMarkersCanvasFlashAS3) -> Optional[int]

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.markerInvoke

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

markerInvoke(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: BW::ScriptObject) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetActive

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

markerSetActive(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetBoundCheckEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

markerSetBoundCheckEnabled(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetCullPlanarEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

markerSetCullPlanarEnabled(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetLocationOffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

markerSetLocationOffset(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: float, arg2: float, arg3: float, arg4: float, arg5: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetMarkerObjectInFocus

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

markerSetMarkerObjectInFocus(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

markerSetMatrix(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: Math.MatrixProvider) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetMinScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

markerSetMinScale(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetRenderInfo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

markerSetRenderInfo(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: float, arg2: Vector4, arg3: Vector4, arg4: float, arg5: Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Graphics and Rendering, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetSticky

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

markerSetSticky(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Timers and Scheduling, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.scaleProperties

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.setIsPivotAtCamera

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIsPivotAtCamera(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Camera and View, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.setMetersLocalization

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMetersLocalization(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Localization and Text, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.stickyMarkerRadiusScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Timers and Scheduling, Vehicles

### GUI.WGVehicleMarkersCanvasFlashAS3.updateCameraAimOffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

updateCameraAimOffset(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

**Additional Topics:** Battle Interface and HUD, Camera and View, Equipment and Consumables, Vehicles

### GUI.WGVehicleMarkersMatrixProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Vehicles

### GUI.Window

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "maxScroll", 
    "minScroll", 
    "scroll"
  ], 
  "bases": [
    "GUI.Simple"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.Window.maxScroll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Window"
}

**Additional Topics:** Equipment and Consumables

### GUI.Window.minScroll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Window"
}

**Additional Topics:** Equipment and Consumables

### GUI.Window.scroll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Window"
}

**Additional Topics:** Equipment and Consumables

### GUI.WorldToClipMP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onlyFront", 
    "target"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Equipment and Consumables

### GUI.WorldToClipMP.onlyFront

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WorldToClipMP"
}

**Additional Topics:** Equipment and Consumables

### GUI.WorldToClipMP.target

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WorldToClipMP"
}

**Additional Topics:** Equipment and Consumables

### GUI.WulfFlashComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "GUI.Flash"
  ]
}

### GUI.delRoot

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

delRoot(arg0: object) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.enableBackgroundBlurFeature

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

enableBackgroundBlurFeature(arg0: int, arg1: bool) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.enableBlurDirection

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

enableBlurDirection(arg0: int, arg1: bool, arg2: bool, arg3: bool, arg4: bool) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.enableMarkerDebugDraw

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

enableMarkerDebugDraw(arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Logging and Diagnostics

### GUI.handleAxisEvent

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

handleAxisEvent(arg0: BW::PyAxisEvent) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### GUI.handleKeyEvent

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

handleKeyEvent(arg0: BW::PyKeyEvent) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### GUI.handleMouseEvent

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

handleMouseEvent(arg0: BW::PyMouseEvent) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### GUI.load

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

(arg0: Union[unicode, ResMgr.DataSection]) -> GUI.Simple

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### GUI.mcursor

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

mcursor() -> GUI.MouseCursor

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### GUI.printRoots

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

printRoots() -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.reSort

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

reSort() -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.roots

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

roots() -> list

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.setBackgroundBlurType

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setBackgroundBlurType(arg0: int, arg1: int) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.setBlurAlphaParams

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setBlurAlphaParams(arg0: int, arg1: float, arg2: float, arg3: float) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.setBlurCenter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setBlurCenter(arg0: int, arg1: int, arg2: int) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.setBlurDispatches

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setBlurDispatches(arg0: int, arg1: int) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.setBlurMipsCount

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setBlurMipsCount(arg0: int, arg1: int) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.setBlurParams

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setBlurParams(arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.setDragDistance

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setDragDistance(arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.setHorizontalBlurAlphas

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setHorizontalBlurAlphas(arg0: int, arg1: float, arg2: float, arg3: float, arg4: float) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.setHorizontalBlurParams

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setHorizontalBlurParams(arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.setRadialApplianceBlurRadius

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setRadialApplianceBlurRadius(arg0: int, arg1: int) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.setResolutionOverride

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setResolutionOverride(arg0: Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.setVerticalBlurAlphas

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setVerticalBlurAlphas(arg0: int, arg1: float, arg2: float, arg3: float, arg4: float) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### GUI.switchArmorInspectorCursor

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

switchArmorInspectorCursor(arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Armor and Protection, Equipment and Consumables, Python API and Object Model

### GUI.syncMousePosition

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

syncMousePosition(arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input

### GUI.wg_setGlyphCacheParams

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

wg_setGlyphCacheParams(numTextures: int = 1, textureWidth: int = 1024, textureHeight: int = 1024, maxSlotHeight: int = 48) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Graphics and Rendering

## Relationships

- GUI.WGTrajectoryDrawer - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGTrajectoryDrawer - **DECLARES_PROPERTY** -> GUI.WGTrajectoryDrawer.visible (Runtime property descriptor)
- GUI.WGTrajectoryDrawer - **DECLARES_METHOD** -> GUI.WGTrajectoryDrawer.setStrategicMode (Runtime class dictionary)
- GUI.WGTrajectoryDrawer - **DECLARES_METHOD** -> GUI.WGTrajectoryDrawer.setColors (Runtime class dictionary)
- GUI.WGTrajectoryDrawer - **DECLARES_METHOD** -> GUI.WGTrajectoryDrawer.setIgnoredIDs (Runtime class dictionary)
- GUI.WGTrajectoryDrawer - **DECLARES_METHOD** -> GUI.WGTrajectoryDrawer.setParams (Runtime class dictionary)
- GUI.WGTrajectoryDrawer - **DECLARES_METHOD** -> GUI.WGTrajectoryDrawer.update (Runtime class dictionary)
- GUI.FlashText - **INHERITS** -> GUI.Simple (Runtime class __bases__)
- GUI.FlashText - **DECLARES_METHOD** -> GUI.FlashText.reset (Runtime class dictionary)
- GUI.FlashText - **DECLARES_PROPERTY** -> GUI.FlashText.font (Runtime property descriptor)
- GUI.FlashText - **DECLARES_PROPERTY** -> GUI.FlashText.text (Runtime property descriptor)
- GUI.FlashText - **DECLARES_METHOD** -> GUI.FlashText.stringWidth (Runtime class dictionary)
- GUI.FlashText - **DECLARES_METHOD** -> GUI.FlashText.stringDimensions (Runtime class dictionary)
- GUI.FlashText - **DECLARES_PROPERTY** -> GUI.FlashText.underline (Runtime property descriptor)
- GUI.FlashText - **DECLARES_PROPERTY** -> GUI.FlashText.fontSize (Runtime property descriptor)
- GUI.FlashText - **DECLARES_PROPERTY** -> GUI.FlashText.multiline (Runtime property descriptor)
- GUI.FlashText - **DECLARES_PROPERTY** -> GUI.FlashText.wordWrap (Runtime property descriptor)
- GUI.FlashText - **DECLARES_PROPERTY** -> GUI.FlashText.explicitSize (Runtime property descriptor)
- GUI.Flash - **INHERITS** -> GUI.Simple (Runtime class __bases__)
- GUI.Flash - **DECLARES_PROPERTY** -> GUI.Flash.moviePath (Runtime property descriptor)
- GUI.Flash - **DECLARES_PROPERTY** -> GUI.Flash.movie (Runtime property descriptor)
- GUI.Flash - **DECLARES_PROPERTY** -> GUI.Flash.wg_inputKeyMode (Runtime property descriptor)
- GUI.Attachment - **INHERITS** -> BigWorld.PyAttachment (Runtime class __bases__)
- GUI.Attachment - **DECLARES_PROPERTY** -> GUI.Attachment.faceCamera (Runtime property descriptor)
- GUI.Attachment - **DECLARES_PROPERTY** -> GUI.Attachment.component (Runtime property descriptor)
- GUI.MouseCursor - **INHERITS** -> GUI.InputCursor (Runtime class __bases__)
- GUI.MouseCursor - **DECLARES_PROPERTY** -> GUI.MouseCursor.dynamic (Runtime property descriptor)
- GUI.MouseCursor - **DECLARES_PROPERTY** -> GUI.MouseCursor.hotSpot (Runtime property descriptor)
- GUI.MouseCursor - **DECLARES_PROPERTY** -> GUI.MouseCursor.visible (Runtime property descriptor)
- GUI.MouseCursor - **DECLARES_PROPERTY** -> GUI.MouseCursor.shape (Runtime property descriptor)
- GUI.MouseCursor - **DECLARES_PROPERTY** -> GUI.MouseCursor.clipped (Runtime property descriptor)
- GUI.MouseCursor - **DECLARES_PROPERTY** -> GUI.MouseCursor.active (Runtime property descriptor)
- GUI.MouseCursor - **DECLARES_PROPERTY** -> GUI.MouseCursor.position (Runtime property descriptor)
- GUI.MouseCursor - **DECLARES_PROPERTY** -> GUI.MouseCursor.inFocus (Runtime property descriptor)
- GUI.MouseCursor - **DECLARES_PROPERTY** -> GUI.MouseCursor.inWindow (Runtime property descriptor)
- GUI.WGSPGGunMarkerDataProvider - **INHERITS** -> GUI.WGAbstractGunMarkerDataProvider (Runtime class __bases__)
- GUI.WGSPGGunMarkerDataProvider - **DECLARES_METHOD** -> GUI.WGSPGGunMarkerDataProvider.reset (Runtime class dictionary)
- GUI.WGSPGGunMarkerDataProvider - **DECLARES_PROPERTY** -> GUI.WGSPGGunMarkerDataProvider.sizeScaleRate (Runtime property descriptor)
- GUI.WGSPGGunMarkerDataProvider - **DECLARES_METHOD** -> GUI.WGSPGGunMarkerDataProvider.getPointsInside (Runtime class dictionary)
- GUI.WGSPGGunMarkerDataProvider - **DECLARES_METHOD** -> GUI.WGSPGGunMarkerDataProvider.setupFlatRadialDispersion (Runtime class dictionary)
- GUI.WGSPGGunMarkerDataProvider - **DECLARES_METHOD** -> GUI.WGSPGGunMarkerDataProvider.update (Runtime class dictionary)
- GUI.WGSPGGunMarkerDataProvider - **DECLARES_METHOD** -> GUI.WGSPGGunMarkerDataProvider.setupConicDispersion (Runtime class dictionary)
- GUI.WGSPGGunMarkerDataProvider - **DECLARES_PROPERTY** -> GUI.WGSPGGunMarkerDataProvider.serverTickLength (Runtime property descriptor)
- GUI.WGSPGGunMarkerDataProvider - **DECLARES_PROPERTY** -> GUI.WGSPGGunMarkerDataProvider.enableSmoothFiltering (Runtime property descriptor)
- GUI.WGSPGGunMarkerDataProvider - **DECLARES_METHOD** -> GUI.WGSPGGunMarkerDataProvider.setRelaxTime (Runtime class dictionary)
- GUI.WGSPGGunMarkerDataProvider - **DECLARES_PROPERTY** -> GUI.WGSPGGunMarkerDataProvider.maxTime (Runtime property descriptor)
- GUI.WGSPGGunMarkerDataProvider - **DECLARES_PROPERTY** -> GUI.WGSPGGunMarkerDataProvider.relaxTime (Runtime property descriptor)
- GUI.GUIComponentSize - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.set (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.flatDistTo (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_PROPERTY** -> GUI.GUIComponentSize.y (Runtime property descriptor)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.tuple (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_PROPERTY** -> GUI.GUIComponentSize.length (Runtime property descriptor)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.normalise (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_PROPERTY** -> GUI.GUIComponentSize.lengthSquared (Runtime property descriptor)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.distSqrTo (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.distTo (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_PROPERTY** -> GUI.GUIComponentSize.x (Runtime property descriptor)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.angle (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_PROPERTY** -> GUI.GUIComponentSize.isReference (Runtime property descriptor)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.cross2D (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.getVector (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.scale (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.setVector (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.list (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.setPitchYaw (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.signedAngle (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.flatDistSqrTo (Runtime class dictionary)
- GUI.GUIComponentSize - **DECLARES_METHOD** -> GUI.GUIComponentSize.dot (Runtime class dictionary)
- GUI.WGHangarVehicleMarker - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGHangarVehicleMarker - **DECLARES_METHOD** -> GUI.WGHangarVehicleMarker.markerSetActive (Runtime class dictionary)
- GUI.WGHangarVehicleMarker - **DECLARES_METHOD** -> GUI.WGHangarVehicleMarker.setMarker (Runtime class dictionary)
- GUI.WGPredictionIndicatorFlash - **INHERITS** -> GUI.Flash (Runtime class __bases__)
- GUI.WGPredictionIndicatorFlash - **DECLARES_METHOD** -> GUI.WGPredictionIndicatorFlash.invoke (Runtime class dictionary)
- GUI.WGPredictionIndicatorFlash - **DECLARES_METHOD** -> GUI.WGPredictionIndicatorFlash.setGlobalYaw (Runtime class dictionary)
- GUI.WGPredictionIndicatorFlash - **DECLARES_PROPERTY** -> GUI.WGPredictionIndicatorFlash.useInvertCameraView (Runtime property descriptor)
- GUI.WGDirectionIndicatorFlash - **INHERITS** -> GUI.Flash (Runtime class __bases__)
- GUI.WGDirectionIndicatorFlash - **DECLARES_PROPERTY** -> GUI.WGDirectionIndicatorFlash.showAlways (Runtime property descriptor)
- GUI.WGDirectionIndicatorFlash - **DECLARES_PROPERTY** -> GUI.WGDirectionIndicatorFlash.relativeRadius (Runtime property descriptor)
- GUI.WGDirectionIndicatorFlash - **DECLARES_PROPERTY** -> GUI.WGDirectionIndicatorFlash.position3D (Runtime property descriptor)
- GUI.MatrixShader - **INHERITS** -> GUI.GUIShader (Runtime class __bases__)
- GUI.MatrixShader - **DECLARES_PROPERTY** -> GUI.MatrixShader.wg_targetUpdating (Runtime property descriptor)
- GUI.MatrixShader - **DECLARES_PROPERTY** -> GUI.MatrixShader.eta (Runtime property descriptor)
- GUI.MatrixShader - **DECLARES_PROPERTY** -> GUI.MatrixShader.target (Runtime property descriptor)
- GUI.MatrixShader - **DECLARES_PROPERTY** -> GUI.MatrixShader.blend (Runtime property descriptor)
- GUI.MatrixShader - **DECLARES_METHOD** -> GUI.MatrixShader.reset (Runtime class dictionary)
- GUI.WGGunMarkerDataProvider - **INHERITS** -> GUI.WGAbstractGunMarkerDataProvider (Runtime class __bases__)
- GUI.WGUIOptimizer - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGUIOptimizer - **DECLARES_METHOD** -> GUI.WGUIOptimizer.getEnable (Runtime class dictionary)
- GUI.WGUIOptimizer - **DECLARES_METHOD** -> GUI.WGUIOptimizer.registerRect (Runtime class dictionary)
- GUI.WGUIOptimizer - **DECLARES_METHOD** -> GUI.WGUIOptimizer.unregisterRects (Runtime class dictionary)
- GUI.WGUIOptimizer - **DECLARES_METHOD** -> GUI.WGUIOptimizer.updateRect (Runtime class dictionary)
- GUI.WGUIOptimizer - **DECLARES_METHOD** -> GUI.WGUIOptimizer.setEnable (Runtime class dictionary)
- GUI.WGUIOptimizer - **DECLARES_METHOD** -> GUI.WGUIOptimizer.unregisterRect (Runtime class dictionary)
- GUI.ColourShader - **INHERITS** -> GUI.GUIShader (Runtime class __bases__)
- GUI.ColourShader - **DECLARES_PROPERTY** -> GUI.ColourShader.start (Runtime property descriptor)
- GUI.ColourShader - **DECLARES_METHOD** -> GUI.ColourShader.reset (Runtime class dictionary)
- GUI.ColourShader - **DECLARES_PROPERTY** -> GUI.ColourShader.end (Runtime property descriptor)
- GUI.ColourShader - **DECLARES_PROPERTY** -> GUI.ColourShader.value (Runtime property descriptor)
- GUI.ColourShader - **DECLARES_PROPERTY** -> GUI.ColourShader.currentValue (Runtime property descriptor)
- GUI.ColourShader - **DECLARES_PROPERTY** -> GUI.ColourShader.middle (Runtime property descriptor)
- GUI.ColourShader - **DECLARES_PROPERTY** -> GUI.ColourShader.colourProvider (Runtime property descriptor)
- GUI.WulfFlashComponent - **INHERITS** -> GUI.Flash (Runtime class __bases__)
- GUI.WGTankIndicatorFlash - **INHERITS** -> GUI.Flash (Runtime class __bases__)
- GUI.WGTankIndicatorFlash - **DECLARES_PROPERTY** -> GUI.WGTankIndicatorFlash.wg_hullMatProv (Runtime property descriptor)
- GUI.WGTankIndicatorFlash - **DECLARES_PROPERTY** -> GUI.WGTankIndicatorFlash.wg_turretMatProv (Runtime property descriptor)
- GUI.WGTankIndicatorFlash - **DECLARES_PROPERTY** -> GUI.WGTankIndicatorFlash.wg_turretYawConstraints (Runtime property descriptor)
- GUI.Frame2 - **INHERITS** -> GUI.Simple (Runtime class __bases__)
- GUI.WGAimFlash - **INHERITS** -> GUI.Flash (Runtime class __bases__)
- GUI.WGAimFlash - **DECLARES_METHOD** -> GUI.WGAimFlash.updateMarkerPos (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **INHERITS** -> GUI.Flash (Runtime class __bases__)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.markerSetMarkerObjectInFocus (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.setMetersLocalization (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.markerSetMinScale (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.markerSetBoundCheckEnabled (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.getAimedAtMarker (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_PROPERTY** -> GUI.WGVehicleMarkersCanvasFlashAS3.stickyMarkerRadiusScale (Runtime property descriptor)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.markerSetActive (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_PROPERTY** -> GUI.WGVehicleMarkersCanvasFlashAS3.activeCameraAimOffset (Runtime property descriptor)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.addMarker (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.markerInvoke (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.markerSetMatrix (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.markerSetSticky (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.delMarker (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.markerSetLocationOffset (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.markerSetRenderInfo (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.updateCameraAimOffset (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_PROPERTY** -> GUI.WGVehicleMarkersCanvasFlashAS3.scaleProperties (Runtime property descriptor)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.markerSetCullPlanarEnabled (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 - **DECLARES_METHOD** -> GUI.WGVehicleMarkersCanvasFlashAS3.setIsPivotAtCamera (Runtime class dictionary)
- GUI.WGSPGCrosshairFlash - **INHERITS** -> GUI.Flash (Runtime class __bases__)
- GUI.WGSPGCrosshairFlash - **DECLARES_METHOD** -> GUI.WGSPGCrosshairFlash.setDataProvider (Runtime class dictionary)
- GUI.WGSPGCrosshairFlash - **DECLARES_METHOD** -> GUI.WGSPGCrosshairFlash.setPointsBaseScale (Runtime class dictionary)
- GUI.WGSPGCrosshairFlash - **DECLARES_METHOD** -> GUI.WGSPGCrosshairFlash.clearDataProvider (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 - **INHERITS** -> GUI.Flash (Runtime class __bases__)
- GUI.WGMinimapFlashAS3 - **DECLARES_METHOD** -> GUI.WGMinimapFlashAS3.moveEntry (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 - **DECLARES_METHOD** -> GUI.WGMinimapFlashAS3.entryInvoke (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 - **DECLARES_METHOD** -> GUI.WGMinimapFlashAS3.delEntry (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 - **DECLARES_PROPERTY** -> GUI.WGMinimapFlashAS3.mapSize (Runtime property descriptor)
- GUI.WGMinimapFlashAS3 - **DECLARES_METHOD** -> GUI.WGMinimapFlashAS3.setArenaBB (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 - **DECLARES_METHOD** -> GUI.WGMinimapFlashAS3.setBackground (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 - **DECLARES_METHOD** -> GUI.WGMinimapFlashAS3.entrySetActive (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 - **DECLARES_METHOD** -> GUI.WGMinimapFlashAS3.addEntry (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 - **DECLARES_METHOD** -> GUI.WGMinimapFlashAS3.entrySetMatrix (Runtime class dictionary)
- GUI.WGCrosshairFlash - **INHERITS** -> GUI.Flash (Runtime class __bases__)
- GUI.WGCrosshairFlash - **DECLARES_METHOD** -> GUI.WGCrosshairFlash.setDataProvider (Runtime class dictionary)
- GUI.WGCrosshairFlash - **DECLARES_METHOD** -> GUI.WGCrosshairFlash.clearDataProvider (Runtime class dictionary)
- GUI.WGVehicleMarkerMP - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- GUI.WGVehicleMarkerMP - **DECLARES_PROPERTY** -> GUI.WGVehicleMarkerMP.scaleRatio (Runtime property descriptor)
- GUI.WGVehicleMarkerMP - **DECLARES_PROPERTY** -> GUI.WGVehicleMarkerMP.constScale (Runtime property descriptor)
- GUI.WGVehicleMarkerMP - **DECLARES_PROPERTY** -> GUI.WGVehicleMarkerMP.target (Runtime property descriptor)
- GUI.WGVehicleMarkerMP - **DECLARES_PROPERTY** -> GUI.WGVehicleMarkerMP.observer (Runtime property descriptor)
- GUI.WGVehicleMarkerMP - **DECLARES_PROPERTY** -> GUI.WGVehicleMarkerMP.clipOffset (Runtime property descriptor)
- GUI.WGVehicleMarkerMP - **DECLARES_PROPERTY** -> GUI.WGVehicleMarkerMP.clampMargin (Runtime property descriptor)
- GUI.WGVehicleMarkerMP - **DECLARES_PROPERTY** -> GUI.WGVehicleMarkerMP.clamp (Runtime property descriptor)
- GUI.WGVehicleMarkerMP - **DECLARES_METHOD** -> GUI.WGVehicleMarkerMP.startScaleAnimation (Runtime class dictionary)
- GUI.InputCursor - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.AABB - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.AABB - **DECLARES_PROPERTY** -> GUI.AABB.source (Runtime property descriptor)
- GUI.AABB - **DECLARES_PROPERTY** -> GUI.AABB.alwaysDisplayChildren (Runtime property descriptor)
- GUI.AABB - **DECLARES_PROPERTY** -> GUI.AABB.absoluteSubspace (Runtime property descriptor)
- GUI.AABB - **DECLARES_PROPERTY** -> GUI.AABB.clipSpaceSource (Runtime property descriptor)
- GUI.AABB - **DECLARES_PROPERTY** -> GUI.AABB.offsetSubspace (Runtime property descriptor)
- GUI.AABB - **DECLARES_PROPERTY** -> GUI.AABB.clipToBox (Runtime property descriptor)
- GUI.WGUIBackgroundBlur - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGUIBackgroundBlur - **DECLARES_METHOD** -> GUI.WGUIBackgroundBlur.addRect (Runtime class dictionary)
- GUI.WGUIBackgroundBlur - **DECLARES_PROPERTY** -> GUI.WGUIBackgroundBlur.enable (Runtime property descriptor)
- GUI.WGUIBackgroundBlur - **DECLARES_METHOD** -> GUI.WGUIBackgroundBlur.removeAllRects (Runtime class dictionary)
- GUI.WGUIBackgroundBlur - **DECLARES_METHOD** -> GUI.WGUIBackgroundBlur.removeRect (Runtime class dictionary)
- GUI.WGUIBackgroundBlur - **DECLARES_PROPERTY** -> GUI.WGUIBackgroundBlur.blurRadius (Runtime property descriptor)
- GUI.WGUIBackgroundBlur - **DECLARES_PROPERTY** -> GUI.WGUIBackgroundBlur.blendMask (Runtime property descriptor)
- GUI.WGUIBackgroundBlur - **DECLARES_PROPERTY** -> GUI.WGUIBackgroundBlur.fadeTime (Runtime property descriptor)
- GUI.WGVehicleCustomizationAnchors - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.updateAnchorPositionAndNormal (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.displayMenu (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.setMainView (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.changeAnchorParams (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.setInterfaceScale (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.setMenuParams (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.addAnchor (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.resetCollisions (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.delAnchor (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.setCollisions (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.setAnchorShift (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.registerInscriptionController (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.attachMenuToAnchor (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors - **DECLARES_METHOD** -> GUI.WGVehicleCustomizationAnchors.displayLine (Runtime class dictionary)
- GUI.WGHitIndicatorFlash - **INHERITS** -> GUI.Flash (Runtime class __bases__)
- GUI.WGHitIndicatorFlash - **DECLARES_METHOD** -> GUI.WGHitIndicatorFlash.offsetRotationElementsInDegree (Runtime class dictionary)
- GUI.WGHitIndicatorFlash - **DECLARES_METHOD** -> GUI.WGHitIndicatorFlash.invoke (Runtime class dictionary)
- GUI.WGHitIndicatorFlash - **DECLARES_METHOD** -> GUI.WGHitIndicatorFlash.setGlobalYaw (Runtime class dictionary)
- GUI.WGHitIndicatorFlash - **DECLARES_PROPERTY** -> GUI.WGHitIndicatorFlash.useInvertCameraView (Runtime property descriptor)
- GUI.SimpleGUI - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WorldToClipMP - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- GUI.WorldToClipMP - **DECLARES_PROPERTY** -> GUI.WorldToClipMP.onlyFront (Runtime property descriptor)
- GUI.WorldToClipMP - **DECLARES_PROPERTY** -> GUI.WorldToClipMP.target (Runtime property descriptor)
- GUI.GUIComponentColour - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.set (Runtime class dictionary)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.flatDistTo (Runtime class dictionary)
- GUI.GUIComponentColour - **DECLARES_PROPERTY** -> GUI.GUIComponentColour.y (Runtime property descriptor)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.tuple (Runtime class dictionary)
- GUI.GUIComponentColour - **DECLARES_PROPERTY** -> GUI.GUIComponentColour.length (Runtime property descriptor)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.normalise (Runtime class dictionary)
- GUI.GUIComponentColour - **DECLARES_PROPERTY** -> GUI.GUIComponentColour.lengthSquared (Runtime property descriptor)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.distSqrTo (Runtime class dictionary)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.distTo (Runtime class dictionary)
- GUI.GUIComponentColour - **DECLARES_PROPERTY** -> GUI.GUIComponentColour.x (Runtime property descriptor)
- GUI.GUIComponentColour - **DECLARES_PROPERTY** -> GUI.GUIComponentColour.isReference (Runtime property descriptor)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.cross2D (Runtime class dictionary)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.getVector (Runtime class dictionary)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.scale (Runtime class dictionary)
- GUI.GUIComponentColour - **DECLARES_PROPERTY** -> GUI.GUIComponentColour.z (Runtime property descriptor)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.setVector (Runtime class dictionary)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.list (Runtime class dictionary)
- GUI.GUIComponentColour - **DECLARES_PROPERTY** -> GUI.GUIComponentColour.w (Runtime property descriptor)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.setPitchYaw (Runtime class dictionary)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.flatDistSqrTo (Runtime class dictionary)
- GUI.GUIComponentColour - **DECLARES_METHOD** -> GUI.GUIComponentColour.dot (Runtime class dictionary)
- GUI.WGPveMinimapGUIComponentAS3 - **INHERITS** -> GUI.WGMinimapFlashAS3 (Runtime class __bases__)
- GUI.WGPveMinimapGUIComponentAS3 - **DECLARES_METHOD** -> GUI.WGPveMinimapGUIComponentAS3.setZoom (Runtime class dictionary)
- GUI.WGPveMinimapGUIComponentAS3 - **DECLARES_METHOD** -> GUI.WGPveMinimapGUIComponentAS3.setMinimapCenterEntry (Runtime class dictionary)
- GUI.WGPveMinimapGUIComponentAS3 - **DECLARES_METHOD** -> GUI.WGPveMinimapGUIComponentAS3.setAnimationParameters (Runtime class dictionary)
- GUI.WGPveMinimapGUIComponentAS3 - **DECLARES_METHOD** -> GUI.WGPveMinimapGUIComponentAS3.setVisibleRect (Runtime class dictionary)
- GUI.GUIShader - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGAbstractGunMarkerDataProvider - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGAbstractGunMarkerDataProvider - **DECLARES_PROPERTY** -> GUI.WGAbstractGunMarkerDataProvider.sizeConstraint (Runtime property descriptor)
- GUI.WGAbstractGunMarkerDataProvider - **DECLARES_PROPERTY** -> GUI.WGAbstractGunMarkerDataProvider.positionMatrixProvider (Runtime property descriptor)
- GUI.WGAbstractGunMarkerDataProvider - **DECLARES_METHOD** -> GUI.WGAbstractGunMarkerDataProvider.updateSizes (Runtime class dictionary)
- GUI.WGAbstractGunMarkerDataProvider - **DECLARES_METHOD** -> GUI.WGAbstractGunMarkerDataProvider.setStartSizes (Runtime class dictionary)
- GUI.WGVehicleMarkersMatrixProvider - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- GUI.WGBinoculars - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGBinoculars - **DECLARES_METHOD** -> GUI.WGBinoculars.resetTextures (Runtime class dictionary)
- GUI.WGBinoculars - **DECLARES_METHOD** -> GUI.WGBinoculars.setEnabled (Runtime class dictionary)
- GUI.WGBinoculars - **DECLARES_METHOD** -> GUI.WGBinoculars.setBackgroundTexture (Runtime class dictionary)
- GUI.WGBinoculars - **DECLARES_METHOD** -> GUI.WGBinoculars.getEnabled (Runtime class dictionary)
- GUI.WGBinoculars - **DECLARES_METHOD** -> GUI.WGBinoculars.setMaskCenter (Runtime class dictionary)
- GUI.WGBinoculars - **DECLARES_METHOD** -> GUI.WGBinoculars.setColorGradingTexture (Runtime class dictionary)
- GUI.WGBinoculars - **DECLARES_METHOD** -> GUI.WGBinoculars.setParams (Runtime class dictionary)
- GUI.WGBinoculars - **DECLARES_METHOD** -> GUI.WGBinoculars.setDistortionTexture (Runtime class dictionary)
- GUI.WGBinoculars - **DECLARES_METHOD** -> GUI.WGBinoculars.setEnableLensEffects (Runtime class dictionary)
- GUI.Text - **INHERITS** -> GUI.Simple (Runtime class __bases__)
- GUI.Text - **DECLARES_METHOD** -> GUI.Text.reset (Runtime class dictionary)
- GUI.Text - **DECLARES_PROPERTY** -> GUI.Text.font (Runtime property descriptor)
- GUI.Text - **DECLARES_PROPERTY** -> GUI.Text.text (Runtime property descriptor)
- GUI.Text - **DECLARES_METHOD** -> GUI.Text.stringWidth (Runtime class dictionary)
- GUI.Text - **DECLARES_METHOD** -> GUI.Text.stringDimensions (Runtime class dictionary)
- GUI.Text - **DECLARES_PROPERTY** -> GUI.Text.colourFormatting (Runtime property descriptor)
- GUI.Text - **DECLARES_PROPERTY** -> GUI.Text.multiline (Runtime property descriptor)
- GUI.Text - **DECLARES_PROPERTY** -> GUI.Text.explicitSize (Runtime property descriptor)
- GUI.Window - **INHERITS** -> GUI.Simple (Runtime class __bases__)
- GUI.Window - **DECLARES_PROPERTY** -> GUI.Window.maxScroll (Runtime property descriptor)
- GUI.Window - **DECLARES_PROPERTY** -> GUI.Window.minScroll (Runtime property descriptor)
- GUI.Window - **DECLARES_PROPERTY** -> GUI.Window.scroll (Runtime property descriptor)
- GUI.ClipShader - **INHERITS** -> GUI.GUIShader (Runtime class __bases__)
- GUI.ClipShader - **DECLARES_METHOD** -> GUI.ClipShader.reset (Runtime class dictionary)
- GUI.ClipShader - **DECLARES_PROPERTY** -> GUI.ClipShader.delay (Runtime property descriptor)
- GUI.ClipShader - **DECLARES_PROPERTY** -> GUI.ClipShader.slant (Runtime property descriptor)
- GUI.ClipShader - **DECLARES_PROPERTY** -> GUI.ClipShader.dynElement (Runtime property descriptor)
- GUI.ClipShader - **DECLARES_PROPERTY** -> GUI.ClipShader.value (Runtime property descriptor)
- GUI.ClipShader - **DECLARES_PROPERTY** -> GUI.ClipShader.dynValue (Runtime property descriptor)
- GUI.ClipShader - **DECLARES_PROPERTY** -> GUI.ClipShader.currentValue (Runtime property descriptor)
- GUI.ClipShader - **DECLARES_METHOD** -> GUI.ClipShader.Mode (Runtime class dictionary)
- GUI.ClipShader - **DECLARES_PROPERTY** -> GUI.ClipShader.speed (Runtime property descriptor)
- GUI.ClipShader - **DECLARES_PROPERTY** -> GUI.ClipShader.mode (Runtime property descriptor)
- GUI.WGScrollingMinimapGUIComponentAS3 - **INHERITS** -> GUI.WGMinimapFlashAS3 (Runtime class __bases__)
- GUI.WGScrollingMinimapGUIComponentAS3 - **DECLARES_METHOD** -> GUI.WGScrollingMinimapGUIComponentAS3.getVisualBound (Runtime class dictionary)
- GUI.WGScrollingMinimapGUIComponentAS3 - **DECLARES_PROPERTY** -> GUI.WGScrollingMinimapGUIComponentAS3.mapSize (Runtime property descriptor)
- GUI.WGScrollingMinimapGUIComponentAS3 - **DECLARES_METHOD** -> GUI.WGScrollingMinimapGUIComponentAS3.changeMinimapZoom (Runtime class dictionary)
- GUI.WGScrollingMinimapGUIComponentAS3 - **DECLARES_METHOD** -> GUI.WGScrollingMinimapGUIComponentAS3.setEntryParameters (Runtime class dictionary)
- GUI.WGScrollingMinimapGUIComponentAS3 - **DECLARES_METHOD** -> GUI.WGScrollingMinimapGUIComponentAS3.setMinimapCenterEntry (Runtime class dictionary)
- GUI.WGScrollingMinimapGUIComponentAS3 - **DECLARES_METHOD** -> GUI.WGScrollingMinimapGUIComponentAS3.setMiniMinimapHighlightProps (Runtime class dictionary)
- GUI.WGScrollingMinimapGUIComponentAS3 - **DECLARES_METHOD** -> GUI.WGScrollingMinimapGUIComponentAS3.getCenterPosition (Runtime class dictionary)
- GUI.Simple - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.heightMode (Runtime property descriptor)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.addChild (Runtime class dictionary)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.handleKeyEvent (Runtime class dictionary)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.handleMouseEvent (Runtime class dictionary)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.height (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.visible (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.verticalPositionMode (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.script (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.dragFocus (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.crossFocus (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.horizontalAnchor (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.size (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.verticalAnchor (Runtime property descriptor)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.eHAnchor (Runtime class dictionary)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.eSizeMode (Runtime class dictionary)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.widthRelative (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.tileHeight (Runtime property descriptor)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.handleAxisEvent (Runtime class dictionary)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.textureName (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.drawWithRestrictedViewPort (Runtime property descriptor)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.eFilterType (Runtime class dictionary)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.width (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.mouseButtonFocus (Runtime property descriptor)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.ePositionMode (Runtime class dictionary)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.save (Runtime class dictionary)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.widthMode (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.parent (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.visibleInAppFocusOnly (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.filterType (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.pixelSnap (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.focus (Runtime property descriptor)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.screenToLocal (Runtime class dictionary)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.moveFocus (Runtime property descriptor)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.eMaterialFX (Runtime class dictionary)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.tiled (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.angle (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.heightRelative (Runtime property descriptor)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.hasChild (Runtime class dictionary)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.dropFocus (Runtime property descriptor)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.reSort (Runtime class dictionary)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.colour (Runtime property descriptor)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.delChild (Runtime class dictionary)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.children (Runtime property descriptor)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.eVAnchor (Runtime class dictionary)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.hitTest (Runtime class dictionary)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.delShader (Runtime class dictionary)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.horizontalPositionMode (Runtime property descriptor)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.localToScreen (Runtime class dictionary)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.shaders (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.tileWidth (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.position (Runtime property descriptor)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.flip (Runtime property descriptor)
- GUI.Simple - **DECLARES_METHOD** -> GUI.Simple.addShader (Runtime class dictionary)
- GUI.Simple - **DECLARES_PROPERTY** -> GUI.Simple.materialFX (Runtime property descriptor)
- GUI.WGVehicleMagneticAimMarkerMatrixProvider - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- GUI.WGMarkerPositionController - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGMarkerPositionController - **DECLARES_METHOD** -> GUI.WGMarkerPositionController.remove (Runtime class dictionary)
- GUI.WGMarkerPositionController - **DECLARES_METHOD** -> GUI.WGMarkerPositionController.clear (Runtime class dictionary)
- GUI.WGMarkerPositionController - **DECLARES_METHOD** -> GUI.WGMarkerPositionController.add (Runtime class dictionary)
- GUI.GUIComponentPosition - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.set (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.flatDistTo (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.distTo (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_PROPERTY** -> GUI.GUIComponentPosition.pitch (Runtime property descriptor)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.distSqrTo (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.cross2D (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.scale (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.angle (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.setVector (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_PROPERTY** -> GUI.GUIComponentPosition.yaw (Runtime property descriptor)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.getVector (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.isZero (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_PROPERTY** -> GUI.GUIComponentPosition.lengthSquared (Runtime property descriptor)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.tuple (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.normalise (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.setPitchYaw (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_PROPERTY** -> GUI.GUIComponentPosition.isReference (Runtime property descriptor)
- GUI.GUIComponentPosition - **DECLARES_PROPERTY** -> GUI.GUIComponentPosition.z (Runtime property descriptor)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.list (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.signedAngle (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.flatDistSqrTo (Runtime class dictionary)
- GUI.GUIComponentPosition - **DECLARES_PROPERTY** -> GUI.GUIComponentPosition.length (Runtime property descriptor)
- GUI.GUIComponentPosition - **DECLARES_PROPERTY** -> GUI.GUIComponentPosition.y (Runtime property descriptor)
- GUI.GUIComponentPosition - **DECLARES_PROPERTY** -> GUI.GUIComponentPosition.x (Runtime property descriptor)
- GUI.GUIComponentPosition - **DECLARES_METHOD** -> GUI.GUIComponentPosition.dot (Runtime class dictionary)