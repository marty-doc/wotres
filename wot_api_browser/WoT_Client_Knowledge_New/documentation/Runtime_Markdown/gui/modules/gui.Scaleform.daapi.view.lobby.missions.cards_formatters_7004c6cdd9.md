# gui.Scaleform.daapi.view.lobby.missions.cards_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.missions.cards_formatters
- **Objects:** 224
- **Updated:** 2026-12-02 11:01:35

## Objects

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/missions/cards_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BattlesCountFormatter", 
    "CARD_FIELDS_FORMATTERS", 
    "CONDITION_ICON", 
    "CONDITION_SIZE", 
    "CardBattleConditionsFormatters", 
    "CardTokenConditionFormatter", 
    "ConditionsFormatter", 
    "DetailedCardBattleConditionsFormatters", 
    "DetailedCardTokenConditionFormatter", 
    "FORMATTER_IDS", 
    "FormattableField", 
    "LOG_ERROR", 
    "MAX_ACHIEVEMENTS_IN_TOOLTIP", 
    "MINIMIZED_FORMATTERS", 
    "MISSIONS_ALIASES", 
    "MissionBonusAndPostBattleCondFormatter", 
    "MissionsBonusConditionsFormatter", 
    "NORMAL_FORMATTERS", 
    "QUESTS", 
    "RES_ICONS", 
    "SoftException", 
    "TOKEN_SIZES", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "TokensConditionFormatter", 
    "_getTooltipData", 
    "_packAchievementsTooltipData", 
    "_packNoGuiCondition", 
    "_packPlayBattleCondition", 
    "_packProgress", 
    "absolute_import", 
    "formatters", 
    "getCondIconBySize", 
    "i18n", 
    "icons", 
    "makeTooltip", 
    "postbattle", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.BattlesCountFormatter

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

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.BattlesCountFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.BattlesCountFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.BattlesCountFormatter._getIconKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.BattlesCountFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CONDITION_ICON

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

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CONDITION_SIZE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "MINIMIZED", 
    "NORMAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALT_DESCR_LINES", 
    "ICON_SIZE", 
    "MAX_CONDITIONS_IN_CARD", 
    "MAX_DESC_LINES", 
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "_packSeparator", 
    "format"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, field)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters._packCondition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters._packConditions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters._packSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "MAX_TOKENS_COUNT", 
    "_CardTokenConditionFormatter__packSimplifiedCondition", 
    "_getFormattedField", 
    "_getIconData", 
    "_getLabel", 
    "_packBattleCondition", 
    "_packCondition", 
    "_packConditionFromDescription", 
    "_packConditions", 
    "_packFullCondition", 
    "format", 
    "getPreformattedConditions"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._CardTokenConditionFormatter__packSimplifiedCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preFormattedCondition, popoverEnable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._getIconData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, preFormattedCondition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, preFormattedCondition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._packBattleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, preFormattedCondition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._packConditionFromDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preFormattedConditions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._packFullCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preFormattedCondition, popoverEnable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter.getPreformattedConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter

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

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter.addFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter.getConditionFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter.hasFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "MAX_CONDITIONS_IN_CARD", 
    "MAX_CONDITIONS_IN_ROW", 
    "MAX_LINES_IN_DESCR", 
    "MAX_OR_SECTIONS", 
    "MIN_LINES_IN_DESCR", 
    "_DetailedCardBattleConditionsFormatters__andFormat", 
    "_DetailedCardBattleConditionsFormatters__orFormat", 
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "_packSeparator", 
    "format"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters._DetailedCardBattleConditionsFormatters__andFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters._DetailedCardBattleConditionsFormatters__orFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size, formattableField)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size, preFormattedCondition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size, conditions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters._packSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getIconData", 
    "_getLabel", 
    "_packBattleCondition", 
    "_packConditionFromDescription", 
    "_packConditions"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter._getIconData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, preFormattedCondition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, preFormattedCondition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter._packBattleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, preFormattedCondition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter._packConditionFromDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preFormattedConditions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FORMATTER_IDS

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

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField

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

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FormattableField object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FormattableField object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField.formatterID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MAX_ACHIEVEMENTS_IN_TOOLTIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MISSIONS_ALIASES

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

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_packSeparator", 
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter._packSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionsBonusConditionsFormatter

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

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS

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

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS.getActionDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS.getAddBottomVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, alliance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS.getDetailsDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleTypeName, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS.getTokenTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.SoftException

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

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOKEN_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters._getTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditionData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters._packAchievementsTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters._packNoGuiCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters._packPlayBattleCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters._packProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (preFormattedCondition)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.getCondIconBySize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (size, iconKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.cards_formatters.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.BattlesCountFormatter - **INHERITS** -> gui.server_events.cond_formatters.bonus._CumulativeResultFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.BattlesCountFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.BattlesCountFormatter._getIconKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.BattlesCountFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.BattlesCountFormatter._getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters._packConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters._packCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters._DetailedCardBattleConditionsFormatters__andFormat (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters._DetailedCardBattleConditionsFormatters__orFormat (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters._packSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters._getFormattedField (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TOKEN_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter._packConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter.addFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter._packCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter.hasFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter.getConditionFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.ConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter._packCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter._packConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.TokensConditionFormatter._getFormattedField (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter._packSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionsBonusConditionsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FORMATTER_IDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CONDITION_SIZE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters._packConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters._packCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters._packSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters._getFormattedField (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters - **IMPORTS** -> gui.server_events.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter._packConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter._getLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter._getIconData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter._packConditionFromDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter._packBattleCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS.getActionDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters - **IMPORTS** -> gui.server_events.cond_formatters.postbattle (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField.args (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField.formatterID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.FormattableField._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._packConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._packConditionFromDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._getIconData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter.getPreformattedConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._packFullCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._packCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._getLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._CardTokenConditionFormatter__packSimplifiedCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._packBattleCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter._getFormattedField (Runtime class dictionary)