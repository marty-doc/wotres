# gui.Scaleform.daapi.view.battle.shared.minimap.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.minimap.settings
- **Objects:** 46
- **Updated:** 2026-12-02 11:00:50

## Objects

### gui.Scaleform.daapi.view.battle.shared.minimap.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ADDITIONAL_FEATURES", 
    "BitmaskHelper", 
    "CIRCLE_STYLE", 
    "CIRCLE_TYPE", 
    "CONTAINER_NAME", 
    "ENTRY_SYMBOL_NAME", 
    "EQ_MARKER_TO_SYMBOL", 
    "Enum", 
    "LAYER_NAMES", 
    "MINIMAP_ATTENTION_SOUND_ID", 
    "MINIMAP_COMPONENT_PATH", 
    "MINIMAP_MAX_SIZE_INDEX", 
    "MINIMAP_MIN_SIZE_INDEX", 
    "MINIMAP_WAS_SPOTTED_RESET_DELAY", 
    "MinimapHPSettings", 
    "MinimapVehModelsSetting", 
    "SIGHT_POINTER_ENTRY_AS3_DESCR", 
    "SettingsTypes", 
    "TRANSFORM_FLAG", 
    "VIEW_RANGE_CIRCLES_AS3_DESCR", 
    "absolute_import", 
    "clampMinimapSizeIndex", 
    "convertSettingToFeatures"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.ADDITIONAL_FEATURES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALWAYS", 
    "BY_REQUEST", 
    "DO_REQUEST", 
    "OFF", 
    "isChanged", 
    "isOn"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.ADDITIONAL_FEATURES.isChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.ADDITIONAL_FEATURES"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.ADDITIONAL_FEATURES.isOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.ADDITIONAL_FEATURES"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper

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

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.getSetBitIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.getSetBitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.hasAllBitsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.hasAnyBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.isBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, bitIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.iterateInt64SetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.iterateSetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.CIRCLE_STYLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALPHA", 
    "COLOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.CIRCLE_STYLE.COLOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.CIRCLE_STYLE"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.CIRCLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DRAW_RANGE", 
    "EMPTY", 
    "MAX_VIEW_RANGE", 
    "MIN_SPOTTING_RANGE", 
    "VIEW_RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.CONTAINER_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALIVE_VEHICLES", 
    "DEAD_VEHICLES", 
    "EQUIPMENTS", 
    "FLAGS", 
    "HQS", 
    "ICONS", 
    "PERSONAL", 
    "PROTECTION_ZONE", 
    "TEAM_POINTS", 
    "ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.ENTRY_SYMBOL_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "ALLY_TEAM_BASE", 
    "ALLY_TEAM_SPAWN", 
    "ANIMATION", 
    "AOE_ARTILLERY_ENTRY", 
    "ARCADE_CAMERA", 
    "ARTILLERY_ENTRY", 
    "ARTILLERY_YELLOW_ENTRY", 
    "ARTY_HIT_DOT_MARKER", 
    "ARTY_MARKER", 
    "ATTENTION_MARKER", 
    "BOMBER_ENTRY", 
    "COMP7_RECON", 
    "CONTROL_POINT", 
    "DEAD_POINT", 
    "DISCOVERED_ITEM_MARKER", 
    "ENEMY_TEAM_BASE", 
    "ENEMY_TEAM_SPAWN", 
    "EPIC_DEPLOY_HQ_ALLY", 
    "EPIC_DEPLOY_HQ_ENEMY", 
    "EPIC_DEPLOY_SECTOR_BASE_ALLY", 
    "EPIC_DEPLOY_SECTOR_BASE_ENEMY", 
    "EPIC_FLP", 
    "EPIC_HQ", 
    "EPIC_HQ_ALLY", 
    "EPIC_HQ_ENEMY", 
    "EPIC_PROTECTION_ZONE", 
    "EPIC_REPAIR", 
    "EPIC_SECTOR", 
    "EPIC_SECTOR_ALLY_BASE", 
    "EPIC_SECTOR_ENEMY_BASE", 
    "EPIC_SECTOR_OVERLAY", 
    "FLAG_POINT_MARKER", 
    "LOCATION_MARKER", 
    "MARK_OBJECTIVE_ATK", 
    "MARK_OBJECTIVE_DEF", 
    "MARK_OBJECTIVE_REPLY_ATK", 
    "MARK_OBJECTIVE_REPLY_DEF", 
    "MARK_POSITION", 
    "NAVIGATION_POINT_MARKER", 
    "RADAR_ANIM", 
    "RECON_ENTRY", 
    "SHOOTING_POINT_MARKER", 
    "SIGHT_POINTER", 
    "SMOKE_ENTRY", 
    "STRATEGIC_CAMERA", 
    "UNSPOTTED_MARKER", 
    "VEHICLE", 
    "VIDEO_CAMERA", 
    "VIEW_POINT", 
    "VIEW_RANGE_CIRCLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.Enum"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.Enum"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.LAYER_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CURSOR", 
    "DIALOGS", 
    "FOCUS_ORDER", 
    "FULLSCREEN_WINDOWS", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "LAYER_ORDER", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUBVIEW", 
    "SYSTEM_MESSAGES", 
    "TOOL_TIPS", 
    "TOP_SUB_VIEW", 
    "UNDEFINED", 
    "VIEWS", 
    "WAITING", 
    "WINDOWS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.MINIMAP_ATTENTION_SOUND_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

minimap_attention

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.MINIMAP_COMPONENT_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_level0.root.view.main.minimap.entriesContainer

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.MINIMAP_MAX_SIZE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.MINIMAP_MIN_SIZE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.MINIMAP_WAS_SPOTTED_RESET_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "Options", 
    "_getOptions", 
    "getDefaultValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageDumpSetting"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings.Options

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings._getOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "OPTIONS", 
    "VEHICLE_MODELS_TYPES", 
    "_getOptions", 
    "getDefaultValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageDumpSetting"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting.OPTIONS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting._getOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.SIGHT_POINTER_ENTRY_AS3_DESCR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AS_SET_MIN_VIEW_ANGLE", 
    "AS_SET_VIEW_ANGLE", 
    "AS_SET_VIEW_RANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.SIGHT_POINTER_ENTRY_AS3_DESCR._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.SIGHT_POINTER_ENTRY_AS3_DESCR"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.SettingsTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MinimapHitPoint", 
    "MinimapVehicles", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.SettingsTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.settings.SettingsTypes"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.TRANSFORM_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT", 
    "FULL", 
    "NO_POSITION", 
    "NO_ROTATION", 
    "NO_SCALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.VIEW_RANGE_CIRCLES_AS3_DESCR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AS_ADD_DYN_CIRCLE", 
    "AS_ADD_MAX_DRAW_CIRCLE", 
    "AS_ADD_MAX_VIEW_CIRCLE", 
    "AS_ADD_MIN_SPOTTING_CIRCLE", 
    "AS_DEL_DYN_CIRCLE", 
    "AS_DEL_MAX_DRAW_CIRCLE", 
    "AS_DEL_MAX_VIEW_CIRCLE", 
    "AS_DEL_MIN_SPOTTING_CIRCLE", 
    "AS_INIT_ARENA_SIZE", 
    "AS_REMOVE_ALL_CIRCLES", 
    "AS_UPDATE_DYN_CIRCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.clampMinimapSizeIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (index)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.minimap.settings.convertSettingToFeatures

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, previous, settingsType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.minimap.settings.VIEW_RANGE_CIRCLES_AS3_DESCR - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.CIRCLE_STYLE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.CIRCLE_STYLE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.CIRCLE_STYLE.COLOR (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.SettingsTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.SettingsTypes - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.SettingsTypes._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.ENTRY_SYMBOL_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.LAYER_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings - **INHERITS** -> account_helpers.settings_core.options.StorageDumpSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings._getOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapHPSettings.Options (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.CIRCLE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.Enum - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.Enum._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.Enum - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.Enum._convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting - **INHERITS** -> account_helpers.settings_core.options.StorageDumpSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting._getOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.MinimapVehModelsSetting.OPTIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.SIGHT_POINTER_ENTRY_AS3_DESCR - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.SIGHT_POINTER_ENTRY_AS3_DESCR - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.SIGHT_POINTER_ENTRY_AS3_DESCR - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.SIGHT_POINTER_ENTRY_AS3_DESCR._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.CONTAINER_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.ADDITIONAL_FEATURES - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.ADDITIONAL_FEATURES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.ADDITIONAL_FEATURES.isOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.ADDITIONAL_FEATURES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings.ADDITIONAL_FEATURES.isChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.settings.TRANSFORM_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)