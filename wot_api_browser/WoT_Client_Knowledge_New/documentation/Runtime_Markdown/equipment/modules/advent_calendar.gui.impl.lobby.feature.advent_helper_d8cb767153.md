# advent_calendar.gui.impl.lobby.feature.advent_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar.gui.impl.lobby.feature.advent_helper
- **Objects:** 154
- **Updated:** 2026-12-02 10:57:20

## Objects

### advent_calendar.gui.impl.lobby.feature.advent_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/advent_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "ADVENT_PRESETS_WITH_DISABLED_ANIMATION", 
    "AccountSettings", 
    "AdventCalendar", 
    "BigWorld", 
    "CustomizationsBonus", 
    "DoorMarkType", 
    "DoorState", 
    "IAdventCalendarController", 
    "IItemsCache", 
    "LootBoxTokensBonus", 
    "NotificationPriorityLevel", 
    "Optional", 
    "R", 
    "RewardType", 
    "SECONDS_IN_DAY", 
    "SystemMessages", 
    "TmanTemplateTokensBonus", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "chain", 
    "dependency", 
    "findFirst", 
    "getAccountTokensAmount", 
    "getAdventCalendarSetting", 
    "getDoorState", 
    "getFirstClosedDayID", 
    "getFlattenedBonuses", 
    "getHolidayOpsStartTime", 
    "getProgressionRewardType", 
    "getQuestNeededTokensCount", 
    "isAdventAnimationEnabled", 
    "logging", 
    "openAndWaitDoor", 
    "pushOpenDoorFailedError", 
    "range", 
    "setAdventCalendarSetting", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.AdventCalendar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FIRST_ENTRY_NOTIFICATION_SHOWING_DAY", 
    "INTRO_SHOWN", 
    "LAST_DAY_POPUP_SEEN", 
    "LAST_HIGHLIGHTED_DOOR", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CustomizationsBonus__getCommonAwardsVOs", 
    "_CustomizationsBonus__getItemTypeStr", 
    "_CustomizationsBonus__itemTooltip", 
    "_getWrappedBonusList", 
    "c11n", 
    "compensation", 
    "getC11nItem", 
    "getCustomizations", 
    "getList", 
    "getWrappedBonus", 
    "hasAnyCustomCompensations", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._CustomizationsBonus__getItemTypeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._CustomizationsBonus__itemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getC11nItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getWrappedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.hasAnyCustomCompensations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.advent_helper.DoorMarkType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "NONE", 
    "NY_MODE", 
    "NY_START", 
    "RANGE", 
    "WDR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.DoorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CLOSED", 
    "EXPIRED", 
    "OPENED", 
    "READY_TO_OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.DoorState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.DoorState"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "format", 
    "formattedList", 
    "getBox", 
    "getIconBySize", 
    "getTooltip", 
    "isShowInGUI", 
    "itemsCache", 
    "lootBoxID", 
    "lootBoxSystem", 
    "tokenID"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.lootBoxID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.tokenID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### advent_calendar.gui.impl.lobby.feature.advent_helper.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.NotificationPriorityLevel"
}

**Additional Topics:** User Interface, Social Features and Communication

### advent_calendar.gui.impl.lobby.feature.advent_helper.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.advent_helper.RewardType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BIG_LOOTBOX", 
    "CREW_MEMBER", 
    "STYLE_2D", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.advent_helper.RewardType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.RewardType"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.advent_helper.SECONDS_IN_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getWrappedBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### advent_calendar.gui.impl.lobby.feature.advent_helper.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.chain"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.chain"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.getAccountTokensAmount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.getAdventCalendarSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.getDoorState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.getFirstClosedDayID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.getFlattenedBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.getHolidayOpsStartTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.getProgressionRewardType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.getQuestNeededTokensCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.advent_helper.isAdventAnimationEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.openAndWaitDoor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.pushOpenDoorFailedError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.advent_helper.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.range"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.range"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.range"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.range"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.range"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.range"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.setAdventCalendarSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### advent_calendar.gui.impl.lobby.feature.advent_helper.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._CustomizationsBonus__getItemTypeStr (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._CustomizationsBonus__itemTooltip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.hasAnyCustomCompensations (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.wrapToItemsPack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getList (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._getWrappedBonusList (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.compensation (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getC11nItem (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getWrappedBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getCustomizations (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.chain - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.chain.from_iterable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.chain - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.chain.next (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AdventCalendar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.DoorMarkType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.gui.impl.lobby.feature.advent_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.advent_helper.RewardType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.RewardType - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.RewardType._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.waitForSync (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.items (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.update (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.tokenID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.formattedList (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.getTooltip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.format (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.lootBoxID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.isShowInGUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.getBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.getIconBySize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.range.count (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.range.index (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.range.stop (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.range.start (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.advent_helper.range.step (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.range._newrange__getitem_slice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.NotificationPriorityLevel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus.isShowInGUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus._getWrappedBonusList (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getNotifications (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setManualData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._getValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setCounters (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFavorites (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearCache (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getCounters (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setNotifications (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._readSection (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._readUserSection (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFilter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.rebindKey (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.convert (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setFavorites (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setFilter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getManualData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._setValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.onSettingsChanging (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.DoorState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.DoorState - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.advent_helper.DoorState._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)