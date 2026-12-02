# gui.impl.lobby.crew.personal_case.personal_data_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.personal_case.personal_data_view
- **Objects:** 332
- **Updated:** 2026-12-02 11:11:31

## Objects

### gui.impl.lobby.crew.personal_case.personal_data_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "AccountSettings", 
    "CREW_SKINS_VIEWED", 
    "CREW_SKIN_PROPERTIES_MASKS", 
    "CompoundDataProvider", 
    "CrewSkin", 
    "CrewSkinUnequip", 
    "CrewSkinsDataProvider", 
    "DataCardState", 
    "DataCardType", 
    "DocumentsDataProvider", 
    "FilterPanelType", 
    "FilterPanelWidget", 
    "FilterState", 
    "GUI_ITEM_TYPE", 
    "GenderRestrictionsLocales", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPersonalTab", 
    "IPlatoonController", 
    "PersonalDataCardModel", 
    "PersonalDataView", 
    "PersonalDataViewModel", 
    "R", 
    "TANKMAN_SEX", 
    "Tankman", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "args2params", 
    "backport", 
    "createBackportTooltipDecorator", 
    "createTooltipData", 
    "decorators", 
    "dependency", 
    "getPersonalDataCardTypeSettings", 
    "localizedFullName", 
    "showDocumentChangeDialog", 
    "showSkinApplyDialog", 
    "tankmen", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Controls and Input, Resources and Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.CREW_SKINS_VIEWED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

crew_skins_viewed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CREW_SKIN_PROPERTIES_MASKS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "EMPTY_MASK", 
    "NATION", 
    "SEX"
  ], 
  "bases": []
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onProviderDataChanged", 
    "initialItemsCount", 
    "itemsCount", 
    "reinit", 
    "subscribe", 
    "unsubscribe", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider._onProviderDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.initialItemsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.itemsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin._crewSkinsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin._skinData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getFirstName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getFreeCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getHistorical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getLastName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getLocalizedFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getNewCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getSex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getSoundSetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getTankmenIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.inAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.isNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinUnequip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinUnequip._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinUnequip"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getConditionSortCriteria", 
    "_getFilterByPersonalDataTypeCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "_removeCurrentItemCriteria", 
    "reinit"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getConditionSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getFilterByPersonalDataTypeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._removeCurrentItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DataCardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT", 
    "DISABLED", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DataCardState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DataCardState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DataCardType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DOCUMENT", 
    "SKIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DataCardType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DataCardType"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Document", 
    "_getConditionSortCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "_removeCurrentItemCriteria", 
    "reinit", 
    "tankman"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider.Document

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Document(icon, firstName, lastName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getConditionSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._removeCurrentItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BARRACKS", 
    "DEFAULT", 
    "MEMBERCHANGE", 
    "PERSONALDATA", 
    "TANKCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelType"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_FilterPanelWidget__amountInfo", 
    "_FilterPanelWidget__fillModel", 
    "_FilterPanelWidget__hasDiscountAlert", 
    "_FilterPanelWidget__isSearchEnabled", 
    "_FilterPanelWidget__mainFilterSettings", 
    "_FilterPanelWidget__onPopoverStateUpdated", 
    "_FilterPanelWidget__onPopoverStatusChanged", 
    "_FilterPanelWidget__onResetFilter", 
    "_FilterPanelWidget__onSearch", 
    "_FilterPanelWidget__onUpdateFilter", 
    "_FilterPanelWidget__panelType", 
    "_FilterPanelWidget__popoverGroupSettings", 
    "_FilterPanelWidget__popoverTitle", 
    "_FilterPanelWidget__popoverTooltipBody", 
    "_FilterPanelWidget__popoverTooltipHeader", 
    "_FilterPanelWidget__popoverView", 
    "_FilterPanelWidget__searchPlaceholder", 
    "_FilterPanelWidget__searchString", 
    "_FilterPanelWidget__searchTooltipBody", 
    "_FilterPanelWidget__searchTooltipHeader", 
    "_FilterPanelWidget__showResetBtn", 
    "_FilterPanelWidget__state", 
    "_FilterPanelWidget__title", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "applyStateToModel", 
    "createPopOver", 
    "hasAppliedFilters", 
    "onPopoverTooltipCreated", 
    "refreshAmountInfo", 
    "resetState", 
    "updateAmountInfo", 
    "updateFilterToggleCounter", 
    "updateHasDiscountAlert", 
    "updatePopoverGroupSettings", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.LAYOUT_ID

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__fillModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onResetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.applyStateToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.hasAppliedFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.refreshAmountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.resetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updateAmountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filteredAmount, totalAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updateFilterToggleCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updateHasDiscountAlert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasDiscountAlert)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updatePopoverGroupSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, popoverGroupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GROUPS", 
    "_clear", 
    "_reinitState", 
    "clear", 
    "reinit", 
    "searchString", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.GROUPS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState._reinitState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.searchString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, fieldID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.GUI_ITEM_TYPE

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.GenderRestrictionsLocales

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onChangeTankman", 
    "onStopAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab.onStopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "getCardState", 
    "getCardType", 
    "getIcon", 
    "getId", 
    "getInventoryCount", 
    "getName", 
    "getNation", 
    "getNewAmount", 
    "getRestrictions", 
    "getRestrictionsType", 
    "setCardState", 
    "setCardType", 
    "setIcon", 
    "setId", 
    "setInventoryCount", 
    "setName", 
    "setNation", 
    "setNewAmount", 
    "setRestrictions"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getCardState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getCardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getInventoryCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getNewAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getRestrictionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setCardState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setCardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setInventoryCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setNewAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "TITLE", 
    "_PersonalDataView__fillCrewSkins", 
    "_PersonalDataView__fillDocumentCard", 
    "_PersonalDataView__fillDocuments", 
    "_PersonalDataView__fillModel", 
    "_PersonalDataView__fillSelectedCard", 
    "_PersonalDataView__fillSkinCard", 
    "_PersonalDataView__filterState", 
    "_PersonalDataView__isTankmanLocked", 
    "_PersonalDataView__onCardSelected", 
    "_PersonalDataView__onFilterStateUpdated", 
    "_PersonalDataView__onInventoryUpdate", 
    "_PersonalDataView__onMembersUpdate", 
    "_PersonalDataView__onNewCardViewed", 
    "_PersonalDataView__onResetFilters", 
    "_PersonalDataView__tankman", 
    "_PersonalDataView__unEquipCrewSkin", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_clear", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "filterPanelWidget", 
    "getTooltipData", 
    "itemsCache", 
    "lobbyContext", 
    "onChangeTankman", 
    "onStopAnimations", 
    "platoonCtrl", 
    "tankman", 
    "tankmanID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.personal_case.IPersonalTab", 
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillCrewSkins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillDocumentCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, card, cardId, icon, firstname, lastname)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillDocuments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillSelectedCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, card)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillSkinCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, card, crewSkin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__isTankmanLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onCardSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onFilterStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onNewCardViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onResetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__unEquipCrewSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.onStopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getCardList", 
    "getCardListType", 
    "getIsCardsLocked", 
    "onCardSelected", 
    "onNewCardViewed", 
    "onResetFilters", 
    "setCardList", 
    "setIsCardsLocked"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.getCardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.getCardListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.getIsCardsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.setCardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.setIsCardsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.TANKMAN_SEX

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.TANKMAN_SEX.getTankmanSex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tmanDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.TANKMAN_SEX"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewFlags"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Python API and Object Model

### gui.impl.lobby.crew.personal_case.personal_data_view.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.getPersonalDataCardTypeSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.personal_case.personal_data_view.localizedFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewSkin)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.showDocumentChangeDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.crew.personal_case.personal_data_view.showSkinApplyDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.crew.personal_case.personal_data_view.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.personal_case.personal_data_view.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

## Relationships

- gui.impl.lobby.crew.personal_case.personal_data_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DataCardState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.DataCardState - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.DataCardState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinUnequip - **INHERITS** -> gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinUnequip - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinUnequip._request (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.personal_case.personal_data_view.GenderRestrictionsLocales - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.GROUPS (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelType - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **INHERITS** -> gui.impl.lobby.crew.personal_case.IPersonalTab (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onNewCardViewed (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__isTankmanLocked (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillSelectedCard (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillSkinCard (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._clear (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__unEquipCrewSkin (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillCrewSkins (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillDocumentCard (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onCardSelected (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillDocuments (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view - **IMPORTS** -> gui.shared.gui_items.Tankman (Runtime module namespace reference)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider.Document (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._removeCurrentItemCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.getCardList (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.setIsCardsLocked (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.setCardList (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.getIsCardsLocked (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.getCardListType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setNewAmount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setInventoryCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getRestrictionsType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setCardState (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getCardType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getCardState (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getInventoryCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getId (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setCardType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getRestrictions (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setRestrictions (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setId (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getNewAmount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.itemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.initialItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider._onProviderDataChanged (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._removeCurrentItemCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getFilterByPersonalDataTypeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DataCardType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.DataCardType - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.DataCardType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.personal_case.personal_data_view.TANKMAN_SEX - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.TANKMAN_SEX.getTankmanSex (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.refreshAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updateFilterToggleCounter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updateHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updateAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.resetState (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.LAYOUT_ID (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.hasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updatePopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.applyStateToModel (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getIconID (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.isNew (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin._crewSkinsConfig (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getRarity (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getLocalizedFullName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getID (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getFirstName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getNewCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getIconName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getTotalCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getSex (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getTankmenIDs (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin._skinData (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getFreeCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getLastName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.inAccount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getHistorical (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getSoundSetID (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)