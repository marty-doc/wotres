# gui.shared.missions.packers.conditions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.missions.packers.conditions
- **Objects:** 93
- **Updated:** 2026-12-02 11:17:07

## Objects

### gui.shared.missions.packers.conditions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/missions/packers/conditions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "BattlesCountFormatter", 
    "BonusConditionPacker", 
    "CONDITION_DEFAULT_NAME", 
    "CONDITION_GROUP_AND", 
    "CONDITION_GROUP_NOP", 
    "CONDITION_GROUP_NOT", 
    "CONDITION_GROUP_OR", 
    "CONDITION_GROUP_TYPE_LIST", 
    "CONDITION_ICON", 
    "CONDITION_SPECIFIC_TYPE_LIST", 
    "CONDITION_TYPE_LIST", 
    "ChallengePostBattleConditionPacker", 
    "ChallengePostBattleConditionsFormatter", 
    "ConditionGroupModel", 
    "FORMATTER_IDS", 
    "FormattableField", 
    "MISSIONS_ALIASES", 
    "MissionsBonusConditionsFormatter", 
    "PlainTextFormatter", 
    "PostBattleConditionPacker", 
    "PreFormattedCondition", 
    "PreFormattedConditionModelPacker", 
    "PreformattedConditionModel", 
    "R", 
    "SoftException", 
    "UIConditionPacker", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "formatters", 
    "getDefaultBattlesCountFormatter", 
    "getDefaultBonusCondPacker", 
    "getDefaultConditionGroupModel", 
    "getDefaultMissionsBonusConditionsFormatter", 
    "getDefaultPlainTextFormatter", 
    "getDefaultPostBattleCondFormatter", 
    "getDefaultPreBattleCondFormatter", 
    "getDefaultPreFormattedConditionModelPacker", 
    "getDefaultPreformattedConditionModel", 
    "getDefaultVehicleCondFormatter", 
    "logging", 
    "postbattle", 
    "prebattle", 
    "typing", 
    "vehicle"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.BattlesCountFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._CumulativeResultFormatter"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.BattlesCountFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.BattlesCountFormatter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.BattlesCountFormatter._getIconKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.BattlesCountFormatter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.BonusConditionPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_convertConditionIntoPreFormattedCondition", 
    "_pack", 
    "packWithPostBattleCondCheck"
  ], 
  "bases": [
    "gui.shared.missions.packers.conditions.UIConditionPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.BonusConditionPacker._convertConditionIntoPreFormattedCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.BonusConditionPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.BonusConditionPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.BonusConditionPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.BonusConditionPacker.packWithPostBattleCondCheck

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, model, isPostBattleConditionPresent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.BonusConditionPacker"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.CONDITION_DEFAULT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

play

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.CONDITION_GROUP_AND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

and

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.CONDITION_GROUP_NOP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

nop

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.CONDITION_GROUP_NOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

not

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.CONDITION_GROUP_OR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

or

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.CONDITION_ICON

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.ChallengePostBattleConditionPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.missions.packers.conditions.PostBattleConditionPacker"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.ChallengePostBattleConditionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.ConditionGroupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "setItems"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.ConditionGroupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.ConditionGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.ConditionGroupModel.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.ConditionGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.ConditionGroupModel.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.ConditionGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.FORMATTER_IDS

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.FormattableField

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.FormattableField._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.FormattableField"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.FormattableField._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FormattableField object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.FormattableField"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.FormattableField._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FormattableField object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.FormattableField"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.FormattableField.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.FormattableField"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.FormattableField.formatterID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.FormattableField"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.MISSIONS_ALIASES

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.MissionsBonusConditionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PlainTextFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_formatters", 
    "getPlainTextFromFormattedField"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives

### gui.shared.missions.packers.conditions.PlainTextFormatter.getPlainTextFromFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, formattableField)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PlainTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives

### gui.shared.missions.packers.conditions.PostBattleConditionPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_convertConditionIntoPreFormattedCondition", 
    "_pack", 
    "getPlayBattleCondition", 
    "packDefaultCondition"
  ], 
  "bases": [
    "gui.shared.missions.packers.conditions.UIConditionPacker"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PostBattleConditionPacker._convertConditionIntoPreFormattedCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PostBattleConditionPacker"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PostBattleConditionPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PostBattleConditionPacker"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PostBattleConditionPacker.getPlayBattleCondition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PostBattleConditionPacker"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PostBattleConditionPacker.packDefaultCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PostBattleConditionPacker"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PreForamttedCondition(titleData, descrData, iconKey, current, total, earned, progressData, conditionData, progressType, sortKey, progressID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "conditionData", 
    "current", 
    "descrData", 
    "earned", 
    "iconKey", 
    "progressData", 
    "progressID", 
    "progressType", 
    "sortKey", 
    "titleData", 
    "total"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PreForamttedCondition object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PreForamttedCondition object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition.conditionData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition.current

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition.descrData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition.earned

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition.iconKey

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition.progressData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition.progressID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition.progressType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition.sortKey

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition.titleData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedCondition.total

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedConditionModelPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreFormattedConditionModelPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (preFormattedConditionTuple, conditionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedConditionModelPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getCurrent", 
    "getDescrData", 
    "getEarned", 
    "getIconKey", 
    "getProgressType", 
    "getSortKey", 
    "getTitleData", 
    "getTotal", 
    "setCurrent", 
    "setDescrData", 
    "setEarned", 
    "setIconKey", 
    "setProgressType", 
    "setSortKey", 
    "setTitleData", 
    "setTotal"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getDescrData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getTitleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setDescrData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setTitleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.missions.packers.conditions.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics, Missions and Objectives

### gui.shared.missions.packers.conditions.UIConditionPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_convertConditionIntoPreFormattedCondition", 
    "_pack", 
    "_packConditions", 
    "_travers", 
    "_traversCondition", 
    "_traversConditionGroup", 
    "_traversConditionItemsList", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.UIConditionPacker._convertConditionIntoPreFormattedCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.UIConditionPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.UIConditionPacker._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.UIConditionPacker._travers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.UIConditionPacker._traversCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.UIConditionPacker._traversConditionGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.UIConditionPacker._traversConditionItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.UIConditionPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Missions and Objectives

### gui.shared.missions.packers.conditions.getDefaultBattlesCountFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hasPostBattleConditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.getDefaultBonusCondPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.getDefaultConditionGroupModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.getDefaultMissionsBonusConditionsFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.getDefaultPlainTextFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives

### gui.shared.missions.packers.conditions.getDefaultPostBattleCondFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.getDefaultPreBattleCondFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.getDefaultPreFormattedConditionModelPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.getDefaultPreformattedConditionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.shared.missions.packers.conditions.getDefaultVehicleCondFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

## Relationships

- gui.shared.missions.packers.conditions.ConditionGroupModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- gui.shared.missions.packers.conditions.ConditionGroupModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.ConditionGroupModel.setItems (Runtime class dictionary)
- gui.shared.missions.packers.conditions.ConditionGroupModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.ConditionGroupModel.getItems (Runtime class dictionary)
- gui.shared.missions.packers.conditions.ConditionGroupModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.ConditionGroupModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.conditions.BattlesCountFormatter - **INHERITS** -> gui.server_events.cond_formatters.bonus._CumulativeResultFormatter (Runtime class __bases__)
- gui.shared.missions.packers.conditions.BattlesCountFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.BattlesCountFormatter._getIconKey (Runtime class dictionary)
- gui.shared.missions.packers.conditions.BattlesCountFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.BattlesCountFormatter._getDescription (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreFormattedConditionModelPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.conditions.PreFormattedConditionModelPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreFormattedConditionModelPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.conditions - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.missions.packers.conditions.MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.conditions - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.setSortKey (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.getIconKey (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.setEarned (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.getCurrent (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.getProgressType (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.getEarned (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.getTotal (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.setIconKey (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.getDescrData (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.setProgressType (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.setCurrent (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.setDescrData (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.getTitleData (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.setTitleData (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.setTotal (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreformattedConditionModel.getSortKey (Runtime class dictionary)
- gui.shared.missions.packers.conditions.BonusConditionPacker - **INHERITS** -> gui.shared.missions.packers.conditions.UIConditionPacker (Runtime class __bases__)
- gui.shared.missions.packers.conditions.BonusConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.BonusConditionPacker.packWithPostBattleCondCheck (Runtime class dictionary)
- gui.shared.missions.packers.conditions.BonusConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.BonusConditionPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.conditions.BonusConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.BonusConditionPacker._convertConditionIntoPreFormattedCondition (Runtime class dictionary)
- gui.shared.missions.packers.conditions - **IMPORTS** -> gui.server_events.formatters (Runtime module namespace reference)
- gui.shared.missions.packers.conditions.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.missions.packers.conditions - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_PROPERTY** -> gui.shared.missions.packers.conditions.PreFormattedCondition.progressID (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreFormattedCondition._make (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_PROPERTY** -> gui.shared.missions.packers.conditions.PreFormattedCondition.titleData (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreFormattedCondition._replace (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PreFormattedCondition._asdict (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_PROPERTY** -> gui.shared.missions.packers.conditions.PreFormattedCondition.conditionData (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_PROPERTY** -> gui.shared.missions.packers.conditions.PreFormattedCondition.total (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_PROPERTY** -> gui.shared.missions.packers.conditions.PreFormattedCondition.progressData (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_PROPERTY** -> gui.shared.missions.packers.conditions.PreFormattedCondition.earned (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_PROPERTY** -> gui.shared.missions.packers.conditions.PreFormattedCondition.iconKey (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_PROPERTY** -> gui.shared.missions.packers.conditions.PreFormattedCondition.sortKey (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_PROPERTY** -> gui.shared.missions.packers.conditions.PreFormattedCondition.current (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_PROPERTY** -> gui.shared.missions.packers.conditions.PreFormattedCondition.descrData (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition - **DECLARES_PROPERTY** -> gui.shared.missions.packers.conditions.PreFormattedCondition.progressType (Runtime property descriptor)
- gui.shared.missions.packers.conditions.MissionsBonusConditionsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter (Runtime class __bases__)
- gui.shared.missions.packers.conditions.PlainTextFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.conditions.PlainTextFormatter - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PlainTextFormatter.getPlainTextFromFormattedField (Runtime class dictionary)
- gui.shared.missions.packers.conditions.FORMATTER_IDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.conditions.ChallengePostBattleConditionsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter (Runtime class __bases__)
- gui.shared.missions.packers.conditions.ChallengePostBattleConditionPacker - **INHERITS** -> gui.shared.missions.packers.conditions.PostBattleConditionPacker (Runtime class __bases__)
- gui.shared.missions.packers.conditions - **IMPORTS** -> gui.server_events.cond_formatters.prebattle (Runtime module namespace reference)
- gui.shared.missions.packers.conditions - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.missions.packers.conditions.PostBattleConditionPacker - **INHERITS** -> gui.shared.missions.packers.conditions.UIConditionPacker (Runtime class __bases__)
- gui.shared.missions.packers.conditions.PostBattleConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PostBattleConditionPacker.getPlayBattleCondition (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PostBattleConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PostBattleConditionPacker.packDefaultCondition (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PostBattleConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PostBattleConditionPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PostBattleConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.PostBattleConditionPacker._convertConditionIntoPreFormattedCondition (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.conditions.UIConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.UIConditionPacker._packConditions (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.UIConditionPacker._travers (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.UIConditionPacker._convertConditionIntoPreFormattedCondition (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.UIConditionPacker._traversCondition (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.UIConditionPacker._traversConditionItemsList (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.UIConditionPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.UIConditionPacker._traversConditionGroup (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.UIConditionPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.conditions - **IMPORTS** -> gui.server_events.cond_formatters.vehicle (Runtime module namespace reference)
- gui.shared.missions.packers.conditions - **IMPORTS** -> gui.server_events.cond_formatters.postbattle (Runtime module namespace reference)
- gui.shared.missions.packers.conditions.FormattableField - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.missions.packers.conditions.FormattableField - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.FormattableField._make (Runtime class dictionary)
- gui.shared.missions.packers.conditions.FormattableField - **DECLARES_PROPERTY** -> gui.shared.missions.packers.conditions.FormattableField.args (Runtime property descriptor)
- gui.shared.missions.packers.conditions.FormattableField - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.FormattableField._replace (Runtime class dictionary)
- gui.shared.missions.packers.conditions.FormattableField - **DECLARES_PROPERTY** -> gui.shared.missions.packers.conditions.FormattableField.formatterID (Runtime property descriptor)
- gui.shared.missions.packers.conditions.FormattableField - **DECLARES_METHOD** -> gui.shared.missions.packers.conditions.FormattableField._asdict (Runtime class dictionary)