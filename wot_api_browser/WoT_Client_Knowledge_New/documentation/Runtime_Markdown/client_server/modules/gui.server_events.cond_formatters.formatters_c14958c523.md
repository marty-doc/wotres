# gui.server_events.cond_formatters.formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.cond_formatters.formatters
- **Objects:** 186
- **Updated:** 2026-12-02 11:16:08

## Objects

### gui.server_events.cond_formatters.formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/cond_formatters/formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "AndGroupFormatter", 
    "CONDITION_ICON", 
    "ConditionFormatter", 
    "ConditionsFormatter", 
    "CumulativableFormatter", 
    "EmptyMissionsFormatter", 
    "FORMATTER_IDS", 
    "FormattableField", 
    "GROUP_TYPE", 
    "GroupFormatter", 
    "LOG_ERROR", 
    "MAX_CONDITIONS_IN_OR_SECTION_SUPPORED", 
    "MISSIONS_ALIASES", 
    "MissionFormatter", 
    "MissionsBattleConditionsFormatter", 
    "MissionsVehicleListFormatter", 
    "NATIONS", 
    "OrGroupFormatter", 
    "QUESTS", 
    "RELATIONS_SCHEME", 
    "RES_ICONS", 
    "SimpleMissionsFormatter", 
    "SoftException", 
    "VEHICLE_CLASSES_SIMPLIFIED", 
    "VEHICLE_TYPES", 
    "_InnerAndGroupFormatter", 
    "i18n", 
    "nations", 
    "packDescriptionField", 
    "packMissionIconCondition", 
    "packSimpleTitle", 
    "text_styles", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.AndGroupFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_format", 
    "getConditionFormatter"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.GroupFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.AndGroupFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.AndGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.AndGroupFormatter.getConditionFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.AndGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.CONDITION_ICON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.ConditionFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_format", 
    "_getSortKey", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.ConditionFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.ConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.ConditionFormatter._getSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.ConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.ConditionFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.ConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.ConditionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "addFormatter", 
    "format", 
    "getConditionFormatter", 
    "hasFormatter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.ConditionsFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.ConditionsFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.ConditionsFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.ConditionsFormatter.addFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.ConditionsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.ConditionsFormatter.getConditionFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.ConditionsFormatter.hasFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.CumulativableFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_formatByGroup", 
    "formatByGroup", 
    "getGroupByValue"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.CumulativableFormatter._formatByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, groupByKey, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.CumulativableFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.CumulativableFormatter.formatByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, groupByKey, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.CumulativableFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.CumulativableFormatter.getGroupByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.CumulativableFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey", 
    "_getTitle"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter._getIconKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.FORMATTER_IDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX", 
    "COMPLEX_RELATION", 
    "CUMULATIVE", 
    "DESCRIPTION", 
    "RELATION", 
    "SIMPLE_TITLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.FormattableField

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

FormattableField(formatterID, args)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "formatterID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.FormattableField._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.FormattableField._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FormattableField object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.FormattableField._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FormattableField object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.FormattableField.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.formatters.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.FormattableField.formatterID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.formatters.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.GROUP_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "AND", 
    "OR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.GroupFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getConditionFormatter"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.GroupFormatter.getConditionFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.GroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.MAX_CONDITIONS_IN_OR_SECTION_SUPPORED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.cond_formatters.formatters.MISSIONS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_RENDERER", 
    "ALTERNATIVE_CONDITIONS_SEPARATOR", 
    "ANG_GROUP_BIG_LINKAGE", 
    "ANG_GROUP_DETAILED_LINKAGE", 
    "ANG_GROUP_LINKAGE", 
    "BATTLE_CONDITION", 
    "BATTLE_CONDITION_SMALL", 
    "CUMULATIVE", 
    "GROUPBY_LEVEL_RENDERER", 
    "GROUPBY_NATION_RENDERER", 
    "GROUPBY_VEHICLE_RENDERER", 
    "GROUPBY_VEH_TYPE_RENDERER", 
    "MINIMIZED_BATTLE_CONDITION", 
    "MINIMIZED_TOKEN_CONDITION", 
    "MISSION_RENDERER_WIDTH_LARGE", 
    "MISSION_RENDERER_WIDTH_SMALL", 
    "MISSION_RENDERER_WIDTH_SWITCH", 
    "NONE", 
    "OR_CONDITIONS_SEPARATOR", 
    "TOKENS_GROUP_BIG_LINKAGE", 
    "TOKEN_CONDITION", 
    "VEHICLE_ITEM_RENDERER", 
    "VEHICLE_TYPE_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey", 
    "_getTitle", 
    "_packGui", 
    "getDescription", 
    "getTitle"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionFormatter._getIconKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionFormatter._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionFormatter._packGui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionFormatter.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionFormatter.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "format", 
    "getConditionFormatter"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter.getConditionFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_MissionsVehicleListFormatter__makeVehicleVO", 
    "_format", 
    "_formatClassesEnumeration", 
    "_formatData", 
    "_getConditionClassesList", 
    "_getConditionData", 
    "_getConditionLevelsList", 
    "_getConditionNationsList", 
    "_getDescription", 
    "_getLabelKey", 
    "_getTitle", 
    "_getTitleKey", 
    "_packGui"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._MissionsVehicleListFormatter__makeVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._formatClassesEnumeration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._formatData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getConditionClassesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, classNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getConditionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getConditionLevelsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getConditionNationsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getLabelKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getTitleKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._packGui

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.NATIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ALL_ENUM", 
    "ALL_GENETIVECASE_ENUM", 
    "CHINA", 
    "CHINA_GENETIVECASE", 
    "CZECH", 
    "CZECH_GENETIVECASE", 
    "FRANCE", 
    "FRANCE_GENETIVECASE", 
    "GERMANY", 
    "GERMANY_GENETIVECASE", 
    "ITALY", 
    "ITALY_GENETIVECASE", 
    "JAPAN", 
    "JAPAN_GENETIVECASE", 
    "POLAND", 
    "POLAND_GENETIVECASE", 
    "SWEDEN", 
    "SWEDEN_GENETIVECASE", 
    "UK", 
    "UK_GENETIVECASE", 
    "USA", 
    "USA_GENETIVECASE", 
    "USSR", 
    "USSR_GENETIVECASE", 
    "all", 
    "genetiveCase"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.NATIONS.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.NATIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.NATIONS.genetiveCase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.NATIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.OrGroupFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_format", 
    "getConditionFormatter"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.GroupFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.OrGroupFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.OrGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.OrGroupFormatter.getConditionFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.OrGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.QUESTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1730, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPTIONALDEVICES", 
    "ACTION_MORE_TYPE_VEHICLES", 
    "ACTION_SHORT_BERTHSPRICES", 
    "ACTION_SHORT_CHANGEROLECOST", 
    "ACTION_SHORT_CLANCREATIONCOST", 
    "ACTION_SHORT_CREDITSDROPSKILLSCOST", 
    "ACTION_SHORT_CREDITSTANKMANCOST", 
    "ACTION_SHORT_DROPSKILLS_MIXED", 
    "ACTION_SHORT_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_MIXED", 
    "ACTION_SHORT_EXCHANGERATE", 
    "ACTION_SHORT_FEMALEPASSPORTCHANGECOST", 
    "ACTION_SHORT_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_SHORT_FREEXPTOTMANXPRATE", 
    "ACTION_SHORT_GOLDDROPSKILLSCOST", 
    "ACTION_SHORT_GOLDTANKMANCOST", 
    "ACTION_SHORT_MUL_EQUIPMENTPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICEALL", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICE", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_SHORT_MUL_SHELLPRICE", 
    "ACTION_SHORT_PAIDREMOVALCOST", 
    "ACTION_SHORT_PASSPORTCHANGECOST", 
    "ACTION_SHORT_PREMIUMPACKET14COST", 
    "ACTION_SHORT_PREMIUMPACKET180COST", 
    "ACTION_SHORT_PREMIUMPACKET1COST", 
    "ACTION_SHORT_PREMIUMPACKET30COST", 
    "ACTION_SHORT_PREMIUMPACKET360COST", 
    "ACTION_SHORT_PREMIUMPACKET3COST", 
    "ACTION_SHORT_PREMIUMPACKET7COST", 
    "ACTION_SHORT_PREMIUMPACKET90COST", 
    "ACTION_SHORT_SET_EQUIPMENTPRICE", 
    "ACTION_SHORT_SET_GOODIEPRICE", 
    "ACTION_SHORT_SET_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_SET_PRICEGROUPPRICE", 
    "ACTION_SHORT_SET_SHELLPRICE", 
    "ACTION_SHORT_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_MIXED", 
    "ACTION_SHORT_SLOTSPRICES", 
    "ACTION_SHORT_TANKMEN_MIXED", 
    "ACTION_SHORT_TRADEINSELLPRICEFACTOR", 
    "ACTION_SHORT_VEHICLEBUYPRICE_MORE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_ONE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_TWO", 
    "ACTION_SHORT_VEHICLERENTPRICE_MORE", 
    "ACTION_SHORT_VEHICLERENTPRICE_ONE", 
    "ACTION_SHORT_VEHICLERENTPRICE_TWO", 
    "ACTION_SHORT_WINXPFACTORMODE_ALWAYS", 
    "ACTION_SHORT_WINXPFACTORMODE_DAILY", 
    "ACTION_TIME_FINISH", 
    "ACTION_TIME_LEFT", 
    "BATTLECONDITION_TASK_STATUS_DONE", 
    "BATTLECONDITION_TASK_STATUS_FAILED", 
    "BATTLEPROGRESS_AFTERBATTLERESULT", 
    "BATTLEPROGRESS_ALERTLABEL_REPAIRMODULES", 
    "BATTLEPROGRESS_ALERTLABEL_TITLE", 
    "BATTLEPROGRESS_DAMAGELEFT", 
    "BATTLEPROGRESS_KILLSLEFT", 
    "BATTLEPROGRESS_LIMITEDBYTIME", 
    "BATTLEPROGRESS_POSITION_ADVANTAGE", 
    "BATTLEPROGRESS_POSITION_LEFT", 
    "BATTLEPROGRESS_POSITION_SHORT", 
    "BONUSES_BOOSTERS_NAME", 
    "BONUSES_BPCOIN_DESCRIPTION", 
    "BONUSES_BPTALER_DESCRIPTION", 
    "BONUSES_COMPENSATION", 
    "BONUSES_COMPENSATION_BODY", 
    "BONUSES_COMPENSATION_HEADER", 
    "BONUSES_CREDITS_DESCRIPTION", 
    "BONUSES_CREWBOOK_TEXT", 
    "BONUSES_CREWSKIN_TEXT", 
    "BONUSES_CRYSTAL_DESCRIPTION", 
    "BONUSES_CUSTOMIZATION_VALUE", 
    "BONUSES_DISCOUNT_NAME", 
    "BONUSES_DOSSIER_ACHIVE", 
    "BONUSES_DOSSIER_BADGE", 
    "BONUSES_EQUIPCOIN_DESCRIPTION", 
    "BONUSES_EVENTCOIN_DESCRIPTION", 
    "BONUSES_FREEXPPERSONALRATE", 
    "BONUSES_FREEXP_DESCRIPTION", 
    "BONUSES_GOLDPERSONALRATE", 
    "BONUSES_GOLD_DESCRIPTION", 
    "BONUSES_ITEMS_NAME", 
    "BONUSES_ITEM_ADDITIONBONUS", 
    "BONUSES_ITEM_BERTHS", 
    "BONUSES_ITEM_CREDITSFACTOR", 
    "BONUSES_ITEM_CREWSKIN", 
    "BONUSES_ITEM_FREEXPFACTOR", 
    "BONUSES_ITEM_PREMIUM", 
    "BONUSES_ITEM_PREMIUMPLUS", 
    "BONUSES_ITEM_SLOTS", 
    "BONUSES_ITEM_TANKMAN", 
    "BONUSES_ITEM_TANKMENXP", 
    "BONUSES_ITEM_TANKMENXPFACTOR", 
    "BONUSES_ITEM_TANKMEN_NO_SKILLS", 
    "BONUSES_ITEM_TANKMEN_WITH_SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.QUESTS.getActionDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.QUESTS.getAddBottomVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, alliance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.QUESTS.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.QUESTS.getDetailsDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleTypeName, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.QUESTS.getTokenTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.RELATIONS_SCHEME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ALTERNATIVE", 
    "DEFAULT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.server_events.cond_formatters.formatters.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.cond_formatters.formatters.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.server_events.cond_formatters.formatters.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.cond_formatters.formatters.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.cond_formatters.formatters.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.cond_formatters.formatters.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.cond_formatters.formatters.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.cond_formatters.formatters.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_format", 
    "_packGui"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter._packGui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.SoftException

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.cond_formatters.formatters._InnerAndGroupFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.GroupFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters._InnerAndGroupFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.formatters._InnerAndGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.packDescriptionField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (description)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.formatters.packMissionIconCondition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.formatters.packSimpleTitle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (title)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.cond_formatters.formatters.AndGroupFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.GroupFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.AndGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.AndGroupFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.AndGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.AndGroupFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.ConditionFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.ConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.ConditionFormatter._getSortKey (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.ConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.ConditionFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.ConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.ConditionFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RELATIONS_SCHEME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.MissionFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.MissionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionFormatter.getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionFormatter._packGui (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionFormatter.getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.CumulativableFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.CumulativableFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.CumulativableFormatter._formatByGroup (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.CumulativableFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.CumulativableFormatter.formatByGroup (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.CumulativableFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.CumulativableFormatter.getGroupByValue (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.OrGroupFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.GroupFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.OrGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.OrGroupFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.OrGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.OrGroupFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.server_events.cond_formatters.formatters.NATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.NATIONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.NATIONS.genetiveCase (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.NATIONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.NATIONS.all (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.ConditionsFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter.addFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter.hasFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.server_events.cond_formatters.formatters.FORMATTER_IDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.GroupFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.GroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.GroupFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters._InnerAndGroupFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.GroupFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters._InnerAndGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters._InnerAndGroupFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getResource (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter._packGui (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getConditionNationsList (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getConditionData (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getTitleKey (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getLabelKey (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getConditionClassesList (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getConditionLevelsList (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._formatClassesEnumeration (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._MissionsVehicleListFormatter__makeVehicleVO (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._packGui (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter._formatData (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.QUESTS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.QUESTS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.QUESTS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.QUESTS.getBonusName (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.QUESTS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.QUESTS.getActionDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.QUESTS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.FormattableField - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters.FormattableField - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.FormattableField._make (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.FormattableField - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.formatters.FormattableField.args (Runtime property descriptor)
- gui.server_events.cond_formatters.formatters.FormattableField - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.FormattableField._replace (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.FormattableField - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.formatters.FormattableField.formatterID (Runtime property descriptor)
- gui.server_events.cond_formatters.formatters.FormattableField - **DECLARES_METHOD** -> gui.server_events.cond_formatters.formatters.FormattableField._asdict (Runtime class dictionary)
- gui.server_events.cond_formatters.formatters.GROUP_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.cond_formatters.formatters - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)