# gui.Scaleform.daapi.view.lobby.session_stats.shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.session_stats.shared
- **Objects:** 37
- **Updated:** 2026-12-02 11:01:54

## Objects

### gui.Scaleform.daapi.view.lobby.session_stats.shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "R", 
    "SESSION_STATS", 
    "SESSION_STATS_CONSTANTS", 
    "SessionStatsSettingsController", 
    "_ECONOMIC_DATA", 
    "_EFFICIENT_DATA", 
    "_INFOTIP_PRECISION", 
    "_PROP_ID_TO_POSITIVE_VALUE_STYLE_MAP", 
    "_VIEW_ECONOMIC_DATA_WITHOUT_SPENIDNG", 
    "_VIEW_ECONOMIC_DATA_WITH_SPENIDNG", 
    "absolute_import", 
    "backport", 
    "getDeltaAsData", 
    "getNationIcon", 
    "getSessionStatsPropImage", 
    "makeHtmlString", 
    "makeTooltip", 
    "makeTooltipData", 
    "nations", 
    "packBattleEfficiencyData", 
    "packEfficiencyPropData", 
    "packLastBattleData", 
    "packTotalData", 
    "packTotalPropData", 
    "precisionFormat", 
    "processRatioValue", 
    "text_styles", 
    "toIntegral", 
    "toNiceNumber", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BATTLES_TAB", 
    "CURRENT_TAB", 
    "ECONOMIC_BLOCK_VIEW", 
    "ECONOMIC_BLOCK_VIEW_WITHOUT_SPENDING", 
    "ECONOMIC_BLOCK_VIEW_WITH_SPENDING", 
    "IS_NEEDED_SAVE_CURRENT_TAB", 
    "IS_NOT_NEEDED_RESET_STATS_EVERY_DAY", 
    "ONLY_ONCE_HINT_SHOWN_FIELD", 
    "SHOW_AVERAGE_DAMAGE", 
    "SHOW_AVERAGE_FRAGS", 
    "SHOW_AVERAGE_VEHICLE_LEVEL", 
    "SHOW_AVERAGE_XP", 
    "SHOW_BLOCKED_DAMAGE", 
    "SHOW_HELP_DAMAGE", 
    "SHOW_RATIO_DAMAGE", 
    "SHOW_RATIO_KILL", 
    "SHOW_SPOTTED", 
    "SHOW_SURVIVED_RATE", 
    "SHOW_WINS", 
    "SHOW_WIN_RATE", 
    "SHOW_WTR", 
    "VEHICLES_TAB", 
    "getAccountEfficiencyBlock", 
    "getCommonBlock", 
    "getEconomicBlockView", 
    "getEfficiencyBlock", 
    "getImmutableEfficiencyBlockParameters", 
    "getVehiclesEfficiencyBlock"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getAccountEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getCommonBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getEconomicBlockView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getImmutableEfficiencyBlockParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getVehiclesEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "SESSION_BATTLE_STATS_VIEW_LINKAGE", 
    "SESSION_BATTLE_STATS_VIEW_PY_ALIAS", 
    "SESSION_STATS_OVERVIEW_PY_ALIAS", 
    "SESSION_STATS_OVERVIEW_VIEW_LINKAGE", 
    "SESSION_STATS_POPOVER", 
    "SESSION_STATS_PROPS_AVERAGE_ASSIST", 
    "SESSION_STATS_PROPS_AVERAGE_DAMAGE", 
    "SESSION_STATS_PROPS_AVERAGE_FRAGS", 
    "SESSION_STATS_PROPS_AVERAGE_VEHICLE_LEVEL", 
    "SESSION_STATS_PROPS_AVERAGE_XP", 
    "SESSION_STATS_PROPS_BLOCKED_DAMAGE", 
    "SESSION_STATS_PROPS_FREE_XP", 
    "SESSION_STATS_PROPS_HELP_DAMAGE", 
    "SESSION_STATS_PROPS_INCOME_CREDITS", 
    "SESSION_STATS_PROPS_INCOME_CRYSTAL", 
    "SESSION_STATS_PROPS_NET_CREDITS", 
    "SESSION_STATS_PROPS_NET_CRYSTAL", 
    "SESSION_STATS_PROPS_RATIO_DAMAGE", 
    "SESSION_STATS_PROPS_RATIO_KILL", 
    "SESSION_STATS_PROPS_SPOTTED", 
    "SESSION_STATS_PROPS_SURVIVED_RATIO", 
    "SESSION_STATS_PROPS_WINS", 
    "SESSION_STATS_PROPS_WIN_RATE", 
    "SESSION_STATS_PROPS_WTR", 
    "SESSION_STATS_PROPS_XP", 
    "SESSION_STATS_SETTINGS_PY_ALIAS", 
    "SESSION_STATS_SETTINGS_VIEW_LINKAGE", 
    "SESSION_VEHICLE_STATS_VIEW_LINKAGE", 
    "SESSION_VEHICLE_STATS_VIEW_PY_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SessionStatsSettingsController__updateSettingsCache", 
    "getDefaultSettings", 
    "getSettings", 
    "itemsCache", 
    "setCurrentTab", 
    "setDefaultSettings", 
    "setSettings", 
    "settingsCore", 
    "start", 
    "stop", 
    "validateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController._SessionStatsSettingsController__updateSettingsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.getDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.setCurrentTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentTab)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.setDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.validateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared._INFOTIP_PRECISION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.getDeltaAsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (deltaVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.getNationIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, width, height)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.getSessionStatsPropImage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.makeTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header, resId, total)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.packBattleEfficiencyData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data, parameters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.packEfficiencyPropData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (randomStats, sessionStats, accountWtr, propId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.packLastBattleData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.packTotalData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.packTotalPropData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sessionStats, propId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.precisionFormat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.processRatioValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.toIntegral

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.toNiceNumber

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.session_stats.shared - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController._SessionStatsSettingsController__updateSettingsCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.getDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.setDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.validateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getEconomicBlockView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getVehiclesEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getCommonBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getImmutableEfficiencyBlockParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getAccountEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)