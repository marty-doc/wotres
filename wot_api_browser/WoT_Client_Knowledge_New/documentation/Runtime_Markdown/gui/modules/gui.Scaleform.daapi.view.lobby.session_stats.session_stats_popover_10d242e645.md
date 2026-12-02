# gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover
- **Objects:** 48
- **Updated:** 2026-12-02 11:01:54

## Objects

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "SESSION_STATS_CONSTANTS", 
    "SessionStatsOverview", 
    "SessionStatsPopover", 
    "SessionStatsPopoverMeta", 
    "SessionStatsSettings", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SESSION_STATS_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_SessionStatsOverview__getButtonStates", 
    "_SessionStatsOverview__getHeaderImg", 
    "_SessionStatsOverview__getSavedTab", 
    "_SessionStatsOverview__getTitle", 
    "_SessionStatsOverview__makeInitVO", 
    "_SessionStatsOverview__onServerSettingChanged", 
    "_SessionStatsOverview__resetStats", 
    "_SessionStatsOverview__saveCurrentTab", 
    "_SessionStatsOverview__timeToClearText", 
    "_SessionStatsOverview__updateHeaderTooltip", 
    "_SessionStatsOverview__updateViewHandler", 
    "_dispose", 
    "_eventsCache", 
    "_itemsCache", 
    "_lobbyContext", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_showHof", 
    "_showStatsResetDialog", 
    "onClickMoreBtn", 
    "onClickResetBtn", 
    "onClickSettingsBtn", 
    "onExpanded", 
    "onTabSelected", 
    "prbDispatcher", 
    "updateData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionStatsOverviewMeta.SessionStatsOverviewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__getButtonStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__getHeaderImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__getSavedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCnt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__makeInitVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__resetStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__saveCurrentTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__timeToClearText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeToClear)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__updateHeaderTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__updateViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._showHof

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._showStatsResetDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.onClickMoreBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.onClickResetBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.onClickSettingsBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.onExpanded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.onTabSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "onShowSettings", 
    "onShowStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SessionStatsPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover.onShowSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover.onShowStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setDataS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopoverMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SessionStatsSettings__getBattlesBlock", 
    "_SessionStatsSettings__getCommonBlocks", 
    "_SessionStatsSettings__getControlsData", 
    "_SessionStatsSettings__getEconomicsBlock", 
    "_SessionStatsSettings__getHeader", 
    "_SessionStatsSettings__setBattleSettingsStatus", 
    "_SessionStatsSettings__setSettings", 
    "_dispose", 
    "_populate", 
    "onClickApplyBtn", 
    "onClickBackBtn", 
    "onClickResetBtn", 
    "onSettingsInputChanged"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionStatsSettingsMeta.SessionStatsSettingsMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__getBattlesBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__getCommonBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__getControlsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__getEconomicsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__setBattleSettingsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings.onClickApplyBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings.onClickBackBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings.onClickResetBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings.onSettingsInputChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, identifier, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopoverMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **INHERITS** -> gui.Scaleform.daapi.view.meta.SessionStatsSettingsMeta.SessionStatsSettingsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__getEconomicsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings.onClickBackBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings.onSettingsInputChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings.onClickResetBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings.onClickApplyBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__getCommonBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__getHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__getBattlesBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__setBattleSettingsStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsSettings._SessionStatsSettings__getControlsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **INHERITS** -> gui.Scaleform.daapi.view.meta.SessionStatsOverviewMeta.SessionStatsOverviewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__updateHeaderTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__resetStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.onClickMoreBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__makeInitVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.onClickResetBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._showHof (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__getSavedTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__saveCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.onExpanded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__updateViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.onTabSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__timeToClearText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__getHeaderImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__getButtonStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview.onClickSettingsBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._SessionStatsOverview__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsOverview._showStatsResetDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SESSION_STATS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SessionStatsPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover.onShowSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover.onShowStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover.SessionStatsPopover._dispose (Runtime class dictionary)