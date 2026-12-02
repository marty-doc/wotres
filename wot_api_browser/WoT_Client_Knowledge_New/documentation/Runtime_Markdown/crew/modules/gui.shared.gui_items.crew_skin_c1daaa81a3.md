# gui.shared.gui_items.crew_skin

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.shared.gui_items.crew_skin
- **Objects:** 169
- **Updated:** 2026-12-02 11:16:34

## Objects

### gui.shared.gui_items.crew_skin

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/crew_skin.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AccountSettings", 
    "CREW_SKINS_VIEWED", 
    "CREW_SKIN_RARITY", 
    "CrewSkin", 
    "FittingItem", 
    "GUI_ITEM_TYPE", 
    "GenderRestrictionsLocales", 
    "NO_CREW_SKIN_ID", 
    "Rarity", 
    "SkinInvData", 
    "TANKMAN_SEX", 
    "absolute_import", 
    "i18n", 
    "localizedFullName", 
    "parseIntCompactDescr", 
    "tankmen", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.shared.gui_items.crew_skin.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.shared.gui_items.crew_skin.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.shared.gui_items.crew_skin.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.shared.gui_items.crew_skin.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.shared.gui_items.crew_skin.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.crew_skin.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.shared.gui_items.crew_skin.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_skin.CREW_SKINS_VIEWED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

crew_skins_viewed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.shared.gui_items.crew_skin.CREW_SKIN_RARITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "EPIC", 
    "RARE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_CrewSkin__freeCount", 
    "_CrewSkin__id", 
    "_CrewSkin__tankmenIDs", 
    "_crewSkinsConfig", 
    "_getDescriptor", 
    "_skinData", 
    "getDescription", 
    "getFirstName", 
    "getFreeCount", 
    "getHistorical", 
    "getID", 
    "getIconID", 
    "getIconName", 
    "getLastName", 
    "getLocalizedFullName", 
    "getNation", 
    "getNewCount", 
    "getRarity", 
    "getSex", 
    "getSoundSetID", 
    "getTankmenIDs", 
    "getTotalCount", 
    "inAccount", 
    "isNew"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin._crewSkinsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_skin.CrewSkin._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.crew_skin.CrewSkin._skinData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getFirstName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getFreeCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getHistorical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getLastName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getLocalizedFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getNewCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getSex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getSoundSetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.getTankmenIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.crew_skin.CrewSkin.getTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.inAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.CrewSkin.isNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 97, 
  "attribute_names": [
    "TARGETS", 
    "_MECHANICS_FACTORY", 
    "_buyPrices", 
    "_compare", 
    "_descriptor", 
    "_fullyConfigured", 
    "_getAltPrice", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "_inventoryCount", 
    "_isBoughtForAltPrice", 
    "_isEnoughMoney", 
    "_isHidden", 
    "_isInitiallyUnlocked", 
    "_isUnlocked", 
    "_mayConsumeWalletResources", 
    "_mayPurchase", 
    "_rentInfo", 
    "_restoreInfo", 
    "_sellPrices", 
    "_sortByType", 
    "buyPrices", 
    "descriptor", 
    "fullDescription", 
    "fullyConfigured", 
    "getBigHighlightType", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBuyPrice", 
    "getConflictedEquipments", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getMechanics", 
    "getOverlayType", 
    "getParams", 
    "getRentPackage", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortInfo", 
    "getTarget", 
    "icon", 
    "iconSmall", 
    "inventoryCount", 
    "isBoughtForAltPrice", 
    "isCollectible", 
    "isForSale", 
    "isHidden", 
    "isInInventory", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInitiallyUnlocked", 
    "isInstalled", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isRemovable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isSecret", 
    "isUnlocked", 
    "level", 
    "longDescriptionSpecial", 
    "longUserName", 
    "mayInstall", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "mayRemove", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentPrice", 
    "name", 
    "rentInfo", 
    "rentLeftTime", 
    "restoreInfo", 
    "sellPrices", 
    "shortDescription", 
    "shortDescriptionSpecial", 
    "shortUserName", 
    "userName", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.TARGETS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem._getAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyPrice, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.crew_skin.FittingItem._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem._isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_skin.FittingItem._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.crew_skin.FittingItem.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.fullyConfigured

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_skin.FittingItem.getBigHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.getBigOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.getBuyPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.getConflictedEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_skin.FittingItem.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.crew_skin.FittingItem.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.getParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_skin.FittingItem.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_skin.FittingItem.getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.getTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isBoughtForAltPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isInInventory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isInitiallyUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_skin.FittingItem.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_skin.FittingItem.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.shared.gui_items.crew_skin.FittingItem.isRemovable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_skin.FittingItem.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_skin.FittingItem.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.isUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.mayObtainForMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.mayObtainWithMoneyExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_skin.FittingItem.mayPurchaseWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_skin.FittingItem.mayRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_skin.FittingItem.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_skin.FittingItem.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.rentInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.restoreInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_skin.FittingItem.sellPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.FittingItem.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.GenderRestrictionsLocales

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "KEYS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_skin.NO_CREW_SKIN_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.Rarity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STRINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.SkinInvData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ITEMS", 
    "OUTFITS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.TANKMAN_SEX

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "AVAILABLE", 
    "FEMALE", 
    "MALE", 
    "NONE", 
    "getTankmanSex"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.crew_skin.TANKMAN_SEX.getTankmanSex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tmanDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_skin.TANKMAN_SEX"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.crew_skin.localizedFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewSkin)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_skin.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.shared.gui_items.crew_skin - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.crew_skin.TANKMAN_SEX - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.TANKMAN_SEX.getTankmanSex (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.SkinInvData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.crew_skin.GenderRestrictionsLocales - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.crew_skin.FittingItem - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getTarget (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isRented (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.sellPrices (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getSellPrice (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isForSale (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.name (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getParams (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.level (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isUnlocked (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.descriptor (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.restoreInfo (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.icon (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isPremium (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.userType (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.rentInfo (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.longUserName (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isSecret (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.TARGETS (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isInInventory (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isRentable (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.userName (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem._sortByType (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem._compare (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.mayRent (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_skin.FittingItem.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getIconID (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.isNew (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin._crewSkinsConfig (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getDescription (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getRarity (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getLocalizedFullName (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getID (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getFirstName (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getNewCount (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getIconName (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getTotalCount (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getNation (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getSex (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getTankmenIDs (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin._skinData (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getFreeCount (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getLastName (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.inAccount (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getHistorical (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.CrewSkin.getSoundSetID (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.Rarity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.crew_skin - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.crew_skin.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.convert (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.crew_skin.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)