# gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components
- **Objects:** 193
- **Updated:** 2026-12-02 11:00:44

## Objects

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "AnimationSequence", 
    "AnimationSequenceMarkerComponent", 
    "BaseMinimapMarkerComponent", 
    "BattleCommStorageKeys", 
    "BigWorld", 
    "BitmaskHelper", 
    "Blending", 
    "COMPONENT_MARKER_TYPE_IDS", 
    "COMPONENT_MARKER_TYPE_NAMES", 
    "CombatSelectedArea", 
    "CommonMarkerType", 
    "ComponentBitMask", 
    "DirectionIndicatorMarkerComponent", 
    "FullscreenMapComponent", 
    "INVALID_TARGET_ID", 
    "ISettingsCore", 
    "LOG_CURRENT_EXCEPTION", 
    "MARKER_SYMBOL_NAME", 
    "MC_NAME", 
    "MarkerType", 
    "Math", 
    "MinimapMarkerComponent", 
    "PolygonalZoneMinimapMarkerComponent", 
    "R", 
    "ReplyStateForMarker", 
    "SWF", 
    "SequenceIDGenerator", 
    "StaticDeathZoneMinimapMarkerComponent", 
    "TerrainMarkerComponent", 
    "W2GTBattleZoneMinimapMarkerComponent", 
    "World2DActionMarkerComponent", 
    "World2DLocationMarkerComponent", 
    "World2DMarkerComponent", 
    "_IMarkerComponentBase", 
    "_getDirectionIndicator", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "division", 
    "indicators", 
    "logging", 
    "makeCallbackWeak", 
    "math", 
    "minimap_utils", 
    "old_div", 
    "settings_constants", 
    "typing", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AnimationSequenceMarkerComponent__onSequenceLoaded", 
    "clear", 
    "configReader", 
    "maskType", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent._AnimationSequenceMarkerComponent__onSequenceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_createMarker", 
    "_deleteMarker", 
    "_getPlugin", 
    "_setupMarker", 
    "attachGUI", 
    "clear", 
    "configReader", 
    "detachGUI", 
    "maskType", 
    "setMarkerMatrix", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.attachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProvider, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.detachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BattleCommStorageKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ENABLE_BATTLE_COMMUNICATION", 
    "ENABLE_COMMENDATIONS_FEEDBACK", 
    "SHOW_BASE_MARKERS", 
    "SHOW_CALLOUT_MESSAGES", 
    "SHOW_COM_IN_PLAYER_LIST", 
    "SHOW_LOCATION_MARKERS", 
    "SHOW_STICKY_MARKERS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.getSetBitIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.getSetBitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.hasAllBitsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.hasAnyBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.isBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, bitIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.iterateInt64SetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.iterateSetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.Blending

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ADD", 
    "MULTIPLY", 
    "NORMAL", 
    "SCREEN", 
    "SUBTRACT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.CommonMarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BASE", 
    "FRONTLINE_BASE", 
    "FRONTLINE_HEADQUARTER", 
    "FRONTLINE_WARNING", 
    "FRONTLINE_WAYPOINT", 
    "LOCATION", 
    "NORMAL", 
    "TARGET_POINT", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.CommonMarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.CommonMarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ComponentBitMask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ANIM_SEQUENCE_MARKER", 
    "DIRECTION_INDICATOR", 
    "FULLSCREEN_MAP_MARKER", 
    "LIST", 
    "MARKER_2D", 
    "MINIMAP_MARKER", 
    "NONE", 
    "TERRAIN_MARKER"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_DIRECT_INDICATOR_MC_NAME", 
    "_DIRECT_INDICATOR_SWF", 
    "_DirectionIndicatorMarkerComponent__currentShape", 
    "_DirectionIndicatorMarkerComponent__onSettingsChanged", 
    "_DirectionIndicatorMarkerComponent__updateVisibility", 
    "attachGUI", 
    "clear", 
    "configReader", 
    "detachGUI", 
    "maskType", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__currentShape

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__updateVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.attachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.detachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.FullscreenMapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.FullscreenMapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.FullscreenMapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.INVALID_TARGET_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MARKER_SYMBOL_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTENTION_MARKER", 
    "EQUIPMENT_MARKER", 
    "FLAG_MARKER", 
    "HEADQUARTER_TYPE", 
    "LOCATION_MARKER", 
    "NAVIGATION_MARKER", 
    "SAFE_ZONE_MARKER", 
    "SECTOR_BASE_TYPE", 
    "SECTOR_WARNING_MARKER", 
    "SHOOTING_MARKER", 
    "STATIC_ARTY_MARKER", 
    "STATIC_OBJECT_MARKER", 
    "STEP_REPAIR_MARKER_TYPE", 
    "TARGET_MARKER", 
    "TARGET_POINT_MARKER", 
    "UNSPOTTED_MARKER_HIT", 
    "VEHICLE_MARKER", 
    "WAYPOINT_MARKER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MC_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_root.directionalIndicatorMc

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PolygonalZoneMinimapMarkerComponent__getMarkerProperties", 
    "_PolygonalZoneMinimapMarkerComponent__isColorBlind", 
    "_PolygonalZoneMinimapMarkerComponent__onSettingsChanged", 
    "_addMask", 
    "_fillMaskingPolygons", 
    "_getGradientSize", 
    "_getSize", 
    "_initPolygon", 
    "_setupMarker", 
    "_updateMasks", 
    "_updatePolygon", 
    "configReader", 
    "detachGUI", 
    "getPolygon", 
    "isVisible", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__getMarkerProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isColorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__isColorBlind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._addMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._fillMaskingPolygons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mask, xc, yc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._getGradientSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._getSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._initPolygon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._updateMasks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._updatePolygon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.detachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.getPolygon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ReplyStateForMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CREATE_STATE", 
    "NO_ACTION", 
    "REPLIED_ALLY_STATE", 
    "REPLIED_ME_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ReplyStateForMarker._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ReplyStateForMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SWF

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleDirectionIndicatorApp.swf

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getPolygon", 
    "isVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent.getPolygon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DEF_COLOR", 
    "DEF_DIRECTION", 
    "DEF_SIZE", 
    "clear", 
    "configReader", 
    "maskType", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "Colors", 
    "DOT_GAP", 
    "DOT_RADIUS", 
    "FILL_ALPHA", 
    "FILL_COLOR", 
    "OUTLINE_ALPHA", 
    "OUTLINE_COLOR", 
    "OUTLINE_THICKNESS", 
    "OutlineStyle", 
    "ZoneState", 
    "_W2GTBattleZoneMinimapMarkerComponent__getMarkerProperties", 
    "_W2GTBattleZoneMinimapMarkerComponent__getState", 
    "_W2GTBattleZoneMinimapMarkerComponent__isColorBlind", 
    "_W2GTBattleZoneMinimapMarkerComponent__isPolygonValid", 
    "_W2GTBattleZoneMinimapMarkerComponent__onSettingsChanged", 
    "_W2GTBattleZoneMinimapMarkerComponent__setIcon", 
    "_W2GTBattleZoneMinimapMarkerComponent__updateColorsProperties", 
    "_W2GTBattleZoneMinimapMarkerComponent__updateState", 
    "_getSize", 
    "_initPolygon", 
    "_setupMarker", 
    "_setupPolygon", 
    "activeZone", 
    "bcMarkerType", 
    "changeVisibility", 
    "configReader", 
    "detachGUI", 
    "highlightZone", 
    "setVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.Colors

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.OutlineStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.ZoneState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__getMarkerProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, colorSection, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__isColorBlind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__isPolygonValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, polygon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon, iconX, iconY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__updateColorsProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._getSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._initPolygon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, polygon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._setupPolygon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.activeZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.bcMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.changeVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.detachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.highlightZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHighlight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "MARKER_BOUNDS", 
    "MARKER_BOUND_MIN_SCALE", 
    "MARKER_CULL_DISTANCE", 
    "MARKER_INNER_BOUNDS", 
    "MARKER_MIN_SCALE", 
    "_deleteMarker", 
    "_onSettingsChanged", 
    "_setupMarker", 
    "bcMarkerType", 
    "configReader", 
    "guiMarkerType", 
    "symbol"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.bcMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.guiMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.symbol

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BOOST_START", 
    "BOUNDS", 
    "BOUNDS_MIN_SCALE", 
    "CULL_DISTANCE", 
    "DISTANCE_FOR_MIN_Y_OFFSET", 
    "INNER_BOUNDS", 
    "MAX_Y_BOOST", 
    "MAX_Y_OFFSET", 
    "MIN_SCALE", 
    "MIN_Y_OFFSET", 
    "_onSettingsChanged", 
    "_setupMarker", 
    "bcMarkerType", 
    "configReader", 
    "guiMarkerType", 
    "symbol", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.bcMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.guiMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.symbol

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_METERS_STRING", 
    "_createMarker", 
    "_deleteMarker", 
    "_onSettingsChanged", 
    "_setupMarker", 
    "attachGUI", 
    "clear", 
    "configReader", 
    "detachGUI", 
    "guiMarkerType", 
    "maskType", 
    "setMarkerMatrix", 
    "setVisible", 
    "symbol", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.attachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProvider, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.detachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.guiMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.symbol

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_idGen", 
    "attachGUI", 
    "bcMarkerType", 
    "clear", 
    "componentID", 
    "configReader", 
    "detachGUI", 
    "isVisible", 
    "maskType", 
    "position", 
    "positionWithOffset", 
    "setMarkerEntity", 
    "setMarkerMatrix", 
    "setMarkerPosition", 
    "setVisible", 
    "settingsCore", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.attachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProvider, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.bcMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.componentID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.detachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.positionWithOffset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setMarkerEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setMarkerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._getDirectionIndicator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (swf, mcName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ComponentBitMask - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent._AnimationSequenceMarkerComponent__onSequenceLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent.getPolygon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent.isVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.symbol (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.guiMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **IMPORTS** -> gui.battle_control.minimap_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.indicators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__currentShape (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__updateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **IMPORTS** -> math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BattleCommStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **IMPORTS** -> CombatSelectedArea (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.OutlineStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.activeZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.changeVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__getMarkerProperties (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__isPolygonValid (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__updateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._getSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.highlightZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.ZoneState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__isColorBlind (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__updateColorsProperties (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__setIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.Colors (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._initPolygon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._setupPolygon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setMarkerPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.componentID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setMarkerEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.isVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.position (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.positionWithOffset (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._updateMasks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__getMarkerProperties (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._addMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._updatePolygon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__isColorBlind (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._getSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.getPolygon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._fillMaskingPolygons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._initPolygon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._getGradientSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.isVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.symbol (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.guiMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ReplyStateForMarker - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ReplyStateForMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ReplyStateForMarker._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.FullscreenMapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.FullscreenMapComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.FullscreenMapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.CommonMarkerType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.CommonMarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.CommonMarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.Blending - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MARKER_SYMBOL_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.symbol (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.guiMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.bcMarkerType (Runtime property descriptor)