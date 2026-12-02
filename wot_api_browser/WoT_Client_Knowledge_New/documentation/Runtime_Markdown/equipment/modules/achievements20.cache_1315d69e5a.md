# achievements20.cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/achievements20.cache
- **Objects:** 66
- **Updated:** 2026-12-02 10:57:17

## Objects

### achievements20.cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/achievements20/cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ALLOWED_ACHIEVEMENT_TYPES", 
    "ALLOWED_CONDITIONS_BY_ACHIEVEMENT_TYPE", 
    "ALLOWED_CUSTOMIZATION_TAGS", 
    "Achievement", 
    "Any", 
    "CUSTOMIZATION_ACHIEVEMENTS_DEPENDENCIES", 
    "CUSTOMIZATION_ACHIEVEMENTS_POP_UPS", 
    "CustomizationType", 
    "DEPRECATED_BONUSES", 
    "Dict", 
    "Enum", 
    "INDICES", 
    "IS_CLIENT", 
    "IS_WEB", 
    "ITEM_CONDITION_KEYS", 
    "ITEM_FILTER_CONDITION_KEYS", 
    "ITEM_TYPES", 
    "ITEM_TYPE_NAMES", 
    "IconPositions", 
    "IconSizeMap", 
    "Iterable", 
    "List", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "NAMES", 
    "Optional", 
    "ProgressiveTypes", 
    "ROOT_ACHIEVEMENT_IDS", 
    "Set", 
    "SoftException", 
    "TYPE_CHECKING", 
    "UIConfigFields", 
    "Union", 
    "VEHICLE_ACHIEVEMENTS_DEPENDENCIES", 
    "VEHICLE_ACHIEVEMENTS_POP_UPS", 
    "VEHICLE_FILTER_CONDITION_KEYS", 
    "_CONFIG_FILE", 
    "_VALID_ICON_POSITIONS", 
    "_VALID_ICON_SIZE_MAPS", 
    "_VALID_PROGRESSIVE_TYPES", 
    "_VALID_UI_CONFIG_KEYS", 
    "_processAchievementDependency", 
    "_readConfig", 
    "absolute_import", 
    "g_cache", 
    "getCache", 
    "getCustomizationItem", 
    "getHelperCache", 
    "getSupportedBonuses", 
    "init", 
    "parseIntCompactDescr", 
    "partial", 
    "readBonusSection", 
    "rmgr", 
    "singleton", 
    "time", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "getActiveStage", 
    "getAllBonuses", 
    "getCurrentDataFromDossier", 
    "getID", 
    "getOwnScore", 
    "getStageBonusByValue", 
    "getStagePointsByValue", 
    "getStageValue", 
    "getType", 
    "initializeValueInDossier", 
    "isAchievedByUnlock", 
    "isAchievementCompleted", 
    "isAnyStageCompleted", 
    "updateValueInDossier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.getActiveStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentValue, currentStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.getAllBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.getCurrentDataFromDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.getOwnScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.getStageBonusByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.getStagePointsByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.getStageValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.initializeValueInDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.isAchievedByUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.isAchievementCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.isAnyStageCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (currentStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Achievement.updateValueInDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Achievement"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### achievements20.cache.CustomizationType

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

**Additional Topics:** Vehicle Customization, Hangar and Garage, Progression and Economy

### achievements20.cache.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Dict"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Enum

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

**Additional Topics:** Progression and Economy

### achievements20.cache.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Enum"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Enum"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Progression and Economy

### achievements20.cache.IS_WEB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.IconPositions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOTTOM", 
    "CENTER", 
    "TOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Progression and Economy

### achievements20.cache.IconPositions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.IconPositions"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.IconSizeMap

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "PERSONAL_MISSIONS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Progression and Economy

### achievements20.cache.IconSizeMap._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.IconSizeMap"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Iterable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Iterable"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Progression and Economy

### achievements20.cache.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.List"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Progression and Economy, Vehicles

### achievements20.cache.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Progression and Economy, Vehicles

### achievements20.cache.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### achievements20.cache.ProgressiveTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "NOT_PROGRESSIVE", 
    "PROGRESSIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Progression and Economy

### achievements20.cache.ProgressiveTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.ProgressiveTypes"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

**Additional Topics:** Progression and Economy

### achievements20.cache.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.Set"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.SoftException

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

**Additional Topics:** Logging and Diagnostics, Progression and Economy

### achievements20.cache.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.UIConfigFields

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BACKGROUND", 
    "ICON_POSITION", 
    "ICON_SIZE_MAP", 
    "ORDER", 
    "STRING_KEY", 
    "THEME", 
    "TYPE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### achievements20.cache.UIConfigFields._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.UIConfigFields"
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### achievements20.cache.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### achievements20.cache._CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/advanced_achievements/advanced_achievements.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### achievements20.cache._processAchievementDependency

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievement, requiredAchievements, dossierDescr, dossierBlockDescr, key, value, prevValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### achievements20.cache._readConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### achievements20.cache.g_cache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_g_cache__data", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_g_cache__totalVehicleAchievement", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "achievements20.cache.g_cache"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.getCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### achievements20.cache.getCustomizationItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (custType, custID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Progression and Economy

### achievements20.cache.getHelperCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### achievements20.cache.getSupportedBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### achievements20.cache.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### achievements20.cache.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### achievements20.cache.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

### achievements20.cache.readBonusSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### achievements20.cache.rmgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

### achievements20.cache.rmgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.rmgr"
}

**Additional Topics:** File System and Packages, Progression and Economy, Resources and Configuration, XML and Game Configuration

### achievements20.cache.rmgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.cache.rmgr"
}

**Additional Topics:** Progression and Economy

### achievements20.cache.singleton

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### achievements20.cache.time

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### achievements20.cache.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### achievements20.cache.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### achievements20.cache.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

## Relationships

- achievements20.cache.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- achievements20.cache.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- achievements20.cache.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- achievements20.cache.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- achievements20.cache.Dict - **DECLARES_METHOD** -> achievements20.cache.Dict._gorg (Runtime class dictionary)
- achievements20.cache.IconPositions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- achievements20.cache.IconPositions - **DECLARES_METHOD** -> achievements20.cache.IconPositions._member_type_ (Runtime class dictionary)
- achievements20.cache.ProgressiveTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- achievements20.cache.ProgressiveTypes - **DECLARES_METHOD** -> achievements20.cache.ProgressiveTypes._member_type_ (Runtime class dictionary)
- achievements20.cache - **EXPOSES_RUNTIME_INSTANCE** -> achievements20.cache.g_cache (Instance found in module global namespace)
- achievements20.cache.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- achievements20.cache.Enum - **DECLARES_METHOD** -> achievements20.cache.Enum._member_type_ (Runtime class dictionary)
- achievements20.cache.Enum - **DECLARES_METHOD** -> achievements20.cache.Enum._convert (Runtime class dictionary)
- achievements20.cache.rmgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- achievements20.cache.rmgr - **DECLARES_METHOD** -> achievements20.cache.rmgr.purge (Runtime class dictionary)
- achievements20.cache.rmgr - **DECLARES_METHOD** -> achievements20.cache.rmgr.openSection (Runtime class dictionary)
- achievements20.cache.Achievement - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.initializeValueInDossier (Runtime class dictionary)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.getType (Runtime class dictionary)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.getStagePointsByValue (Runtime class dictionary)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.getID (Runtime class dictionary)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.isAchievedByUnlock (Runtime class dictionary)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.getAllBonuses (Runtime class dictionary)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.isAnyStageCompleted (Runtime class dictionary)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.updateValueInDossier (Runtime class dictionary)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.isAchievementCompleted (Runtime class dictionary)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.getCurrentDataFromDossier (Runtime class dictionary)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.getStageBonusByValue (Runtime class dictionary)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.getActiveStage (Runtime class dictionary)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.getOwnScore (Runtime class dictionary)
- achievements20.cache.Achievement - **DECLARES_METHOD** -> achievements20.cache.Achievement.getStageValue (Runtime class dictionary)
- achievements20.cache.IconSizeMap - **INHERITS** -> enum.Enum (Runtime class __bases__)
- achievements20.cache.IconSizeMap - **DECLARES_METHOD** -> achievements20.cache.IconSizeMap._member_type_ (Runtime class dictionary)
- achievements20.cache.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- achievements20.cache.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- achievements20.cache.List - **DECLARES_METHOD** -> achievements20.cache.List._gorg (Runtime class dictionary)
- achievements20.cache - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- achievements20.cache.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- achievements20.cache.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- achievements20.cache.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- achievements20.cache.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- achievements20.cache.Set - **DECLARES_METHOD** -> achievements20.cache.Set._gorg (Runtime class dictionary)
- achievements20.cache - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- achievements20.cache.UIConfigFields - **INHERITS** -> enum.Enum (Runtime class __bases__)
- achievements20.cache.UIConfigFields - **DECLARES_METHOD** -> achievements20.cache.UIConfigFields._member_type_ (Runtime class dictionary)
- achievements20.cache.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- achievements20.cache.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- achievements20.cache.Iterable - **DECLARES_METHOD** -> achievements20.cache.Iterable._gorg (Runtime class dictionary)