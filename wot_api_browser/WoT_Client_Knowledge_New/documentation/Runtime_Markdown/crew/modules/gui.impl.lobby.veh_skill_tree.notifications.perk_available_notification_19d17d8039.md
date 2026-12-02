# gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification
- **Objects:** 104
- **Updated:** 2026-12-02 11:14:02

## Objects

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountSettings", 
    "FUNCTIONAL_FLAG", 
    "IGlobalListener", 
    "IItemsCache", 
    "NotificationBase", 
    "PerkAvailableNotification", 
    "PerkAvailableViewModel", 
    "TRAINING_FLAGS", 
    "VEH_SKILL_TREE_POPUP_SHOWN", 
    "dependency", 
    "fillVehicleModel", 
    "showVehicleHubVehSkillTree"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_NotificationBase__updatePrebattleControls", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_closeNotificationCenter", 
    "_finalize", 
    "_getEvents", 
    "_getPayload", 
    "_isPopUp", 
    "_linkageData", 
    "_onLoading", 
    "_update", 
    "linkageData"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._closeNotificationCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._getPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase.linkageData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PerkAvailableNotification__isButtonDisabled", 
    "_PerkAvailableNotification__itemsCache", 
    "_PerkAvailableNotification__onClose", 
    "_PerkAvailableNotification__onGoToProgression", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_update", 
    "onPrbEntitySwitched", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerStateChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._PerkAvailableNotification__isButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._PerkAvailableNotification__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._PerkAvailableNotification__onGoToProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsDisabled", 
    "getVehicleType", 
    "onClose", 
    "onGoToProgression", 
    "setIsDisabled", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.TRAINING_FLAGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4202496

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.VEH_SKILL_TREE_POPUP_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehSkillTreePopupShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.showVehicleHubVehSkillTree

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Vehicles

## Relationships

- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.vehicle (Runtime property descriptor)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.onUnitPlayerRemoved (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._PerkAvailableNotification__onGoToProgression (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._update (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._PerkAvailableNotification__isButtonDisabled (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._PerkAvailableNotification__onClose (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setSessionSettings (Runtime class dictionary)