# gui.pet_system.pet_ui_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.pet_system.pet_ui_settings
- **Objects:** 72
- **Updated:** 2026-12-02 11:14:50

## Objects

### gui.pet_system.pet_ui_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/pet_system/pet_ui_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountSettings", 
    "EVENT_BUS_SCOPE", 
    "PetSystem", 
    "PetUISettings", 
    "deepcopy", 
    "events_constants", 
    "g_eventBus", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings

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

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Platform and System Integration

### gui.pet_system.pet_ui_settings.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Platform and System Integration

### gui.pet_system.pet_ui_settings.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### gui.pet_system.pet_ui_settings.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### gui.pet_system.pet_ui_settings.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### gui.pet_system.pet_ui_settings.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### gui.pet_system.pet_ui_settings.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### gui.pet_system.pet_ui_settings.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### gui.pet_system.pet_ui_settings.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_ui_settings.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_ui_settings.PetSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "SEEN_IN_STORAGE_PET_IDS", 
    "SEEN_PET_LEVELS", 
    "SEEN_PET_NAME_IDS", 
    "SEEN_PROMO_PET_IDS", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.PetUISettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getSetting", 
    "_setSetting", 
    "addSeenPromoPetID", 
    "getLastSeenSynergyLevel", 
    "getSeenInStoragePetIDs", 
    "getSeenPetNameIDs", 
    "getSeenPromoPetIDs", 
    "setLastSeenSynergyLevel", 
    "setSeenInStoragePetIDs", 
    "setSeenPetNameIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.PetUISettings._getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.PetUISettings._setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.PetUISettings.addSeenPromoPetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, seenPetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.PetUISettings.getLastSeenSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.PetUISettings.getSeenInStoragePetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.PetUISettings.getSeenPetNameIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.PetUISettings.getSeenPromoPetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.PetUISettings.setLastSeenSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.PetUISettings.setSeenInStoragePetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, seenPetIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.PetUISettings.setSeenPetNameIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, seenPetNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.pet_system.pet_ui_settings.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.pet_system.pet_ui_settings.PetUISettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_ui_settings.PetUISettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.PetUISettings._setSetting (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.PetUISettings.getSeenPetNameIDs (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.PetUISettings.setSeenInStoragePetIDs (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.PetUISettings.setSeenPetNameIDs (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.PetUISettings._getSetting (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.PetUISettings.getLastSeenSynergyLevel (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.PetUISettings.getSeenPromoPetIDs (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.PetUISettings.getSeenInStoragePetIDs (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.PetUISettings.setLastSeenSynergyLevel (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.PetUISettings.addSeenPromoPetID (Runtime class dictionary)
- gui.pet_system.pet_ui_settings - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.pet_system.pet_ui_settings - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.pet_system.pet_ui_settings.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_ui_settings.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getNotifications (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.setManualData (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings._getValue (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.setCounters (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getFavorites (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.clearCache (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getCounters (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.setNotifications (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings._readSection (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings._readUserSection (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getFilter (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.setSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.rebindKey (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.convert (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.setFavorites (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.setFilter (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getManualData (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings._setValue (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings - **DECLARES_METHOD** -> gui.pet_system.pet_ui_settings.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetSystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)