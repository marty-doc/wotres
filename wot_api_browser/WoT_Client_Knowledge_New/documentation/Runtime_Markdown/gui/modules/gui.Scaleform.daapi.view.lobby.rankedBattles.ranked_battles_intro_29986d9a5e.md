# gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro
- **Objects:** 192
- **Updated:** 2026-12-02 11:01:49

## Objects

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/rankedBattles/ranked_battles_intro.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AccountSettings", 
    "BLOCKS_COUNT", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "GUI_START_BEHAVIOR", 
    "GuiSettingsBehavior", 
    "IRankedBattlesController", 
    "ISettingsCore", 
    "LobbySubView", 
    "R", 
    "RANKEDBATTLES_CONSTS", 
    "RANKED_MAIN_PAGE_SOUND_SPACE", 
    "RankedBattlesIntro", 
    "RankedBattlesIntroMeta", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "getRankedBattlesIntroPageUrl", 
    "getUniqueViewName", 
    "showBrowserOverlayView", 
    "sound_web_api", 
    "text_styles", 
    "ui_web_api", 
    "webApiCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.BLOCKS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.GUI_START_BEHAVIOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

GUI_START_BEHAVIOR

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.GuiSettingsBehavior

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BIRTHDAY_CALENDAR_INTRO_SHOWED", 
    "CLAN_SUPPLY_INTRO_SHOWN", 
    "COMP7_YEARLY_ANIMATION_SEEN", 
    "CREW_MENTORING_LICENSE_AWARDS_SHOWN", 
    "CREW_PE_WELCOME_SHOWN", 
    "DISPLAY_PLATOON_MEMBER_CLICKED", 
    "FREE_XP_INFO_DIALOG_SHOWED", 
    "IS_PRESTIGE_ONBOARDING_VIEWED", 
    "PRESTIGE_FIRST_ENTRY_NOTIFICATION_SHOWN", 
    "RANKED_WELCOME_VIEW_SHOWED", 
    "RANKED_WELCOME_VIEW_STARTED", 
    "VEH_POST_PROGRESSION_UNLOCK_MSG_NEED_SHOW", 
    "W2GT_APPLIED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.LobbySubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.LobbySubView.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.R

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RANKEDBATTLES_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "INTRO_STATE_BEFORE_SEASON", 
    "INTRO_STATE_DISABLED", 
    "INTRO_STATE_NORMAL", 
    "RANKED_BATTLES_INFO_ID", 
    "RANKED_BATTLES_RANKS_ID", 
    "RANKED_BATTLES_RATING_ID", 
    "RANKED_BATTLES_REWARDS_ID", 
    "RANKED_BATTLES_REWARDS_LEAGUES_ID", 
    "RANKED_BATTLES_REWARDS_RANKEDS_ID", 
    "RANKED_BATTLES_REWARDS_YEAR_ID", 
    "RANKED_BATTLES_SHOP_ID", 
    "RANKED_BATTLES_YEAR_RATING_ID", 
    "RANKED_REWARDS_RANK_CURRENT", 
    "RANKED_REWARDS_RANK_LOCKED", 
    "RANKED_REWARDS_RANK_NEXT", 
    "RANKED_REWARDS_RANK_RECEIVED", 
    "RANKED_REWARDS_REWARDS_COUNT_4", 
    "RANKED_REWARDS_REWARDS_COUNT_5", 
    "RANKED_REWARDS_REWARDS_COUNT_7", 
    "RANKED_REWARDS_REWARD_SIZE_BIG", 
    "RANKED_REWARDS_REWARD_SIZE_SMALL", 
    "RANKED_REWARDS_YEAR_BIG", 
    "RANKED_REWARDS_YEAR_LARGE", 
    "RANKED_REWARDS_YEAR_MAIN_AVAILABLE_FOR", 
    "RANKED_REWARDS_YEAR_MEDIUM", 
    "RANKED_REWARDS_YEAR_SMALL", 
    "STATUS_ID_CURRENT", 
    "STATUS_ID_DONE", 
    "STATUS_ID_LOCK", 
    "WIDGET_MEDIUM_WIDTH", 
    "WIDGET_SMALL_WIDTH", 
    "YEAR_REWARD_SELECTED_STATUSES", 
    "YEAR_REWARD_STATUS_CURRENT", 
    "YEAR_REWARD_STATUS_CURRENT_CHOOSE", 
    "YEAR_REWARD_STATUS_CURRENT_FINAL", 
    "YEAR_REWARD_STATUS_LOCKED", 
    "YEAR_REWARD_STATUS_LOCKED_FINAL", 
    "YEAR_REWARD_STATUS_PASSED", 
    "YEAR_REWARD_STATUS_PASSED_FINAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RANKED_MAIN_PAGE_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_RankedBattlesIntro__getShowStateFlags", 
    "_RankedBattlesIntro__rankedController", 
    "_RankedBattlesIntro__setShowStateFlags", 
    "_RankedBattlesIntro__settingsCore", 
    "_RankedBattlesIntro__showVideo", 
    "_RankedBattlesIntro__update", 
    "_RankedBattlesIntro__updateTimer", 
    "_dispose", 
    "_populate", 
    "onAcceptClick", 
    "onClose", 
    "onDetailedClick", 
    "onPlayVideoClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.RankedBattlesIntroMeta.RankedBattlesIntroMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._RankedBattlesIntro__getShowStateFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._RankedBattlesIntro__setShowStateFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._RankedBattlesIntro__showVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._RankedBattlesIntro__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._RankedBattlesIntro__updateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro.onAcceptClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro.onDetailedClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro.onPlayVideoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_setAlertMessageBlockDataS", 
    "as_setBeforeSeasonBlockDataS", 
    "as_setDataS", 
    "onAcceptClick", 
    "onClose", 
    "onDetailedClick", 
    "onPlayVideoClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.as_setAlertMessageBlockDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.as_setBeforeSeasonBlockDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.onAcceptClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.onDetailedClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.onPlayVideoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.getRankedBattlesIntroPageUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.getUniqueViewName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewAlias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.webApiCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*apiProviders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.LobbySubView - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.LobbySubView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro - **IMPORTS** -> web.web_client_api.sound (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro - **IMPORTS** -> web.web_client_api.ui (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.GuiSettingsBehavior - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro - **INHERITS** -> gui.Scaleform.daapi.view.meta.RankedBattlesIntroMeta.RankedBattlesIntroMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro.onAcceptClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._RankedBattlesIntro__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro.onPlayVideoClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._RankedBattlesIntro__showVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro.onDetailedClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._RankedBattlesIntro__getShowStateFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._RankedBattlesIntro__updateTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntro._RankedBattlesIntro__setShowStateFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RANKEDBATTLES_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.as_setBeforeSeasonBlockDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.onPlayVideoClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.as_setAlertMessageBlockDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.onDetailedClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.onAcceptClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.RankedBattlesIntroMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_intro.SFViewLoadParams.uiImpl (Runtime property descriptor)