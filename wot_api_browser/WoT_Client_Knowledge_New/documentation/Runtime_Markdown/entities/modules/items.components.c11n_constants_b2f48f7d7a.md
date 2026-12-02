# items.components.c11n_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/items.components.c11n_constants
- **Objects:** 58
- **Updated:** 2026-12-02 11:20:07

## Objects

### items.components.c11n_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/c11n_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ApplyArea", 
    "AttachmentLogic", 
    "AttachmentSize", 
    "AttachmentTags", 
    "AttachmentType", 
    "C11N_GUN_APPLY_REGIONS", 
    "C11N_GUN_REGION", 
    "C11N_MASK_REGION", 
    "C11N_MAX_REGION_NUM", 
    "CUSTOMIZATION_SLOTS_VEHICLE_PARTS", 
    "CamouflageTilingType", 
    "CamouflageTilingTypeNameToType", 
    "CamouflageTilingTypeNames", 
    "CustomizationDisplayType", 
    "CustomizationNamesToTypes", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "DEFAULT_DECAL_ANCHOR_SHIFT", 
    "DEFAULT_DECAL_CLIP_ANGLE", 
    "DEFAULT_DECAL_SCALE_FACTORS", 
    "DEFAULT_DECAL_TINT_COLOR", 
    "DEFAULT_GLOSS", 
    "DEFAULT_METALLIC", 
    "DEFAULT_PALETTE", 
    "DEFAULT_POSITION", 
    "DEFAULT_ROTATION", 
    "DEFAULT_SCALE", 
    "DEFAULT_SCALE_FACTOR_ID", 
    "DecalType", 
    "DecalTypeNames", 
    "EASING_TRANSITION_DURATION", 
    "EDITING_STYLE_REASONS", 
    "EMPTY_ITEM_ID", 
    "HANGER_POSTFIX", 
    "HIDDEN_CAMOUFLAGE_ID", 
    "IMMEDIATE_TRANSITION_DURATION", 
    "ImageOptions", 
    "ItemTags", 
    "MAX_ATTACHMENTS", 
    "MAX_CAMOUFLAGE_PATTERN_SIZE", 
    "MAX_ITEMS_FOR_BUY_OPERATION", 
    "MAX_OUTFIT_LENGTH", 
    "MAX_PROJECTION_DECALS", 
    "MAX_PROJECTION_DECALS_PER_AREA", 
    "MAX_SEQUENCES", 
    "MAX_STAT_TRACKERS", 
    "MAX_USERS_PROJECTION_DECALS", 
    "ModificationType", 
    "NO_OUTFIT_DATA", 
    "Options", 
    "PROJECTION_DECALS_SCALE_ID_VALUES", 
    "ProjectionDecalDirectionTags", 
    "ProjectionDecalFormTags", 
    "ProjectionDecalMatchingTags", 
    "ProjectionDecalPreferredTags", 
    "ProjectionDecalType", 
    "RENT_DEFAULT_BATTLES", 
    "RENT_IS_ALMOST_OVER_VALUE", 
    "Rarity", 
    "SLOT_DEFAULT_ALLOWED_MODEL", 
    "SLOT_TYPE_NAMES", 
    "SeasonType", 
    "SeasonTypeNames", 
    "SoftException", 
    "StatTrackerStatistic", 
    "StyleFlags", 
    "TOTAL_COUNTER_TYPE_DESCR", 
    "UNBOUND_VEH_KEY", 
    "absolute_import", 
    "reduce", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.ApplyArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ALL", 
    "CAMOUFLAGE_REGIONS", 
    "CAMOUFLAGE_REGIONS_VALUE", 
    "CHASSIS", 
    "CHASSIS_1", 
    "CHASSIS_2", 
    "CHASSIS_3", 
    "CHASSIS_PAINT_REGIONS", 
    "CHASSIS_REGIONS", 
    "CHASSIS_REGIONS_VALUE", 
    "DECAL_REGIONS", 
    "DECAL_REGIONS_VALUE", 
    "EMBLEM_REGIONS", 
    "EMBLEM_REGIONS_VALUE", 
    "GUN", 
    "GUN_1", 
    "GUN_2", 
    "GUN_3", 
    "GUN_CAMOUFLAGE_REGIONS", 
    "GUN_DECAL_REGIONS", 
    "GUN_EMBLEM_REGIONS", 
    "GUN_INSCRIPTION_REGIONS", 
    "GUN_INSIGNIA_REGIONS", 
    "GUN_PAINT_REGIONS", 
    "GUN_PERSONAL_NUMBER_REGIONS", 
    "GUN_REGIONS", 
    "GUN_REGIONS_VALUE", 
    "HULL", 
    "HULL_1", 
    "HULL_2", 
    "HULL_3", 
    "HULL_CAMOUFLAGE_REGIONS", 
    "HULL_DECAL_REGIONS", 
    "HULL_EMBLEM_REGIONS", 
    "HULL_INSCRIPTION_REGIONS", 
    "HULL_INSIGNIA_REGIONS", 
    "HULL_PAINT_REGIONS", 
    "HULL_PERSONAL_NUMBER_REGIONS", 
    "HULL_REGIONS", 
    "HULL_REGIONS_VALUE", 
    "INSCRIPTION_REGIONS", 
    "INSCRIPTION_REGIONS_VALUE", 
    "INSIGNIA_REGIONS", 
    "INSIGNIA_REGIONS_VALUE", 
    "MODIFICATION_REGIONS", 
    "NONE", 
    "PAINT_REGIONS", 
    "PAINT_REGIONS_VALUE", 
    "PERSONAL_NUMBER_REGIONS", 
    "PERSONAL_NUMBER_REGIONS_VALUE", 
    "RANGE", 
    "RANGE_REGIONS_VALUE", 
    "TURRET", 
    "TURRET_1", 
    "TURRET_2", 
    "TURRET_3", 
    "TURRET_CAMOUFLAGE_REGIONS", 
    "TURRET_DECAL_REGIONS", 
    "TURRET_EMBLEM_REGIONS", 
    "TURRET_INSCRIPTION_REGIONS", 
    "TURRET_INSIGNIA_REGIONS", 
    "TURRET_PAINT_REGIONS", 
    "TURRET_PERSONAL_NUMBER_REGIONS", 
    "TURRET_REGIONS", 
    "TURRET_REGIONS_VALUE", 
    "USER_PAINT_ALLOWED_REGIONS", 
    "getAppliedCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_constants.ApplyArea"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.AttachmentLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "FLAGS", 
    "FLAG_ANIMATION", 
    "FLAG_PART", 
    "PREFAB", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.AttachmentSize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "LARGE", 
    "MEDIUM", 
    "SMALL", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.AttachmentTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "ROTATABLE", 
    "SCALABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.AttachmentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "GUN", 
    "GUN_LEFT", 
    "GUN_MANTLET", 
    "GUN_RIGHT", 
    "GUN_SLOTS", 
    "GUN_STATIC", 
    "TURRET", 
    "UNIVERSAL", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.C11N_GUN_REGION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.C11N_MASK_REGION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.C11N_MAX_REGION_NUM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.CamouflageTilingType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ABSOLUTE", 
    "LEGACY", 
    "NONE", 
    "RANGE", 
    "RELATIVE", 
    "RELATIVEWITHFACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.c11n_constants.CustomizationDisplayType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FANTASTICAL", 
    "HISTORICAL", 
    "NON_HISTORICAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_constants.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_constants.DEFAULT_DECAL_ANCHOR_SHIFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_constants.DEFAULT_DECAL_CLIP_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_constants.DEFAULT_GLOSS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.509

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.DEFAULT_METALLIC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.23

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.DEFAULT_PALETTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.DEFAULT_SCALE_FACTOR_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.DecalType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EMBLEM", 
    "INSCRIPTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_constants.EASING_TRANSITION_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.EDITING_STYLE_REASONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "IS_EDITABLE", 
    "NOT_EDITABLE", 
    "NOT_HAVE_ANY_PROGRESSIVE_DECALS", 
    "NOT_REACHED_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_constants.EMPTY_ITEM_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22222

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.HANGER_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_hanger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.HIDDEN_CAMOUFLAGE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.c11n_constants.IMMEDIATE_TRANSITION_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.ImageOptions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FULL_RGB", 
    "NONE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.ItemTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_NATIONAL_EMBLEM", 
    "BATTLE_EFFECT", 
    "DIM", 
    "DISABLE_VERTICAL_MIRROR", 
    "FULL_RGB", 
    "HIDDEN_IN_UI", 
    "HIDE_IF_INCOMPATIBLE", 
    "IGR", 
    "IS_3D", 
    "LOCKED_ON_VEHICLE", 
    "NATIONAL_EMBLEM", 
    "ONLY_VERTICAL_MIRROR", 
    "PREMIUM_IGR", 
    "PROGRESSION_REQUIRED", 
    "PROGRESSION_REWIND_ENABLED", 
    "QUESTS_PROGRESSION", 
    "RARE", 
    "SHOW_DISABLED", 
    "STYLE_ONLY", 
    "STYLE_PROGRESSION", 
    "STYLE_SERIAL_NUMBER", 
    "VEHICLE_BOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.MAX_ATTACHMENTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.MAX_CAMOUFLAGE_PATTERN_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.c11n_constants.MAX_ITEMS_FOR_BUY_OPERATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### items.components.c11n_constants.MAX_OUTFIT_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1024

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.MAX_PROJECTION_DECALS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_constants.MAX_PROJECTION_DECALS_PER_AREA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_constants.MAX_SEQUENCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.MAX_STAT_TRACKERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.c11n_constants.MAX_USERS_PROJECTION_DECALS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_constants.ModificationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CAMOUFLAGE_AGE", 
    "GLOSS", 
    "METALLIC", 
    "PAINT_AGE", 
    "PAINT_FADING", 
    "UNDEFINED", 
    "USE_NEW_WEAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.Options

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "COMBO_MIRRORED", 
    "MIRRORED_HORIZONTALLY", 
    "MIRRORED_VERTICALLY", 
    "NONE", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS_VALUE", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.ProjectionDecalDirectionTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "ANY", 
    "FRONT", 
    "LEFT", 
    "LEFT_TO_RIGHT", 
    "PREFIX", 
    "RIGHT", 
    "RIGHT_TO_LEFT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_constants.ProjectionDecalFormTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "PREFIX", 
    "RECT1X2", 
    "RECT1X3", 
    "RECT1X4", 
    "RECT1X6", 
    "SQUARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_constants.ProjectionDecalMatchingTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "COVER", 
    "MIMIC", 
    "SAFE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_constants.ProjectionDecalPreferredTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "PREFIX", 
    "RECT1X2", 
    "RECT1X3", 
    "RECT1X4", 
    "RECT1X6", 
    "SQUARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_constants.ProjectionDecalType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "POSITION", 
    "TAGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_constants.RENT_DEFAULT_BATTLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### items.components.c11n_constants.RENT_IS_ALMOST_OVER_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.Rarity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "FILTERABLE", 
    "LEGENDARY", 
    "RARE", 
    "UI_EFFECT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.SLOT_DEFAULT_ALLOWED_MODEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.c11n_constants.SLOT_TYPE_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ALL", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "DECALS", 
    "EDITABLE_STYLE_DELETABLE", 
    "EFFECT", 
    "EMBLEM", 
    "FIXED", 
    "FIXED_EMBLEM", 
    "FIXED_INSCRIPTION", 
    "FIXED_PROJECTION_DECAL", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "PAINT", 
    "PROJECTION_DECAL", 
    "STAT_TRACKER", 
    "STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_constants.SeasonType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### items.components.c11n_constants.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### items.components.c11n_constants.StatTrackerStatistic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "KILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.c11n_constants.StyleFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "EMPTY", 
    "ENABLED", 
    "INSTALLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_constants.TOTAL_COUNTER_TYPE_DESCR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### items.components.c11n_constants.UNBOUND_VEH_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.reduce

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_constants.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- items.components.c11n_constants.StyleFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ModificationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.StatTrackerStatistic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.SeasonType - **DECLARES_METHOD** -> items.components.c11n_constants.SeasonType.fromArenaKind (Runtime class dictionary)
- items.components.c11n_constants.CustomizationDisplayType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.AttachmentTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.AttachmentSize - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.AttachmentLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ApplyArea - **DECLARES_METHOD** -> items.components.c11n_constants.ApplyArea.getAppliedCount (Runtime class dictionary)
- items.components.c11n_constants.ProjectionDecalMatchingTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ProjectionDecalPreferredTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items.components.c11n_constants.Rarity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.EDITING_STYLE_REASONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.DecalType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.AttachmentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.SLOT_TYPE_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ItemTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.CamouflageTilingType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ProjectionDecalType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ProjectionDecalFormTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ProjectionDecalDirectionTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)