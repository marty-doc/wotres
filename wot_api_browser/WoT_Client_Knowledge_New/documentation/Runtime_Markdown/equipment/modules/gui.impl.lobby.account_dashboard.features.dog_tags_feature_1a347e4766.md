# gui.impl.lobby.account_dashboard.features.dog_tags_feature

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.account_dashboard.features.dog_tags_feature
- **Objects:** 186
- **Updated:** 2026-12-02 11:10:23

## Objects

### gui.impl.lobby.account_dashboard.features.dog_tags_feature

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettings", 
    "AnimatedDogTagComposer", 
    "BigWorld", 
    "DOG_TAGS", 
    "DOG_TAGS_CONFIG", 
    "DogTagComposerLobby", 
    "DogTagsEvent", 
    "DogTagsFeature", 
    "DogTagsModel", 
    "EVENT_BUS_SCOPE", 
    "FeatureItem", 
    "IGameSessionController", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "LUI_RULES", 
    "dependency", 
    "g_eventBus", 
    "replaceNoneKwargsModel", 
    "showAnimatedDogTags", 
    "showDogTags"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings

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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_fillItemsArray", 
    "fillAnimatedDogTags", 
    "fillEntryPoint", 
    "fillModel", 
    "fillRequiredAchievement", 
    "getInitialIndex", 
    "getSelectedDogTag"
  ], 
  "bases": [
    "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer._fillItemsArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsArray, components, unlockedIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillAnimatedDogTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillRequiredAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, unlockKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.getInitialIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsArray, backgroundId, engravingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.getSelectedDogTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DOG_TAGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dogTags

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DOG_TAGS_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dog_tags_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_DogTagComposerLobby__getComponentProgress", 
    "_DogTagComposerLobby__getUnlockThresholdForGrade", 
    "_createSection", 
    "_fillComponentModel", 
    "_fillItems", 
    "_fillSectionArray", 
    "_getCorrespondingCompModel", 
    "_getDossier", 
    "_getSortedKeys", 
    "_getVisibleComponents", 
    "_limitedUIController", 
    "fillEntryPoint", 
    "fillGrid", 
    "fillModel", 
    "getSelectedDogTag", 
    "isDogTagEquipped", 
    "lobbyContext", 
    "updateComponentModel"
  ], 
  "bases": [
    "gui.dog_tag_composer.DogTagComposerClient"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compId, grade)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._createSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components, unlockedIds, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._fillComponentModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._fillItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components, itemsArray, unlocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._fillSectionArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, components, unlockedComponents, sectionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getCorrespondingCompModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (viewModel, comp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getSortedKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getVisibleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (unlockedComponents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.fillEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.fillGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.fillModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.getSelectedDogTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.isDogTagEquipped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.updateComponentModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "COUNTERS_UPDATED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_DogTagsFeature__gameSession", 
    "_DogTagsFeature__limitedUIController", 
    "_DogTagsFeature__lobbyContext", 
    "_DogTagsFeature__onAccountSettingsChanging", 
    "_DogTagsFeature__onAnimatedDogTagClick", 
    "_DogTagsFeature__onCountersUpdated", 
    "_DogTagsFeature__onCustomizableDogTagClick", 
    "_DogTagsFeature__onDogTagDataChanged", 
    "_DogTagsFeature__onLuiRuleDogTagCompleted", 
    "_DogTagsFeature__onServerSettingsChanged", 
    "_DogTagsFeature__updateModel", 
    "_DogTagsFeature__updatePrem", 
    "_animatedComposer", 
    "_customizableComposer", 
    "_dtHelper", 
    "_fillModel", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onAccountSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onAnimatedDogTagClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onCountersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature"
}

**Additional Topics:** Statistics and Analytics, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onCustomizableDogTagClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onDogTagDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onLuiRuleDogTagCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__updatePrem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "animatedDogTag", 
    "customizableDogTag", 
    "getAnimatedDogTagType", 
    "getCustomizableDogTagType", 
    "getIsEnabled", 
    "setIsEnabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.animatedDogTag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.customizableDogTag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.getAnimatedDogTagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.getCustomizableDogTagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_fillModel", 
    "createPopOverContent", 
    "createToolTipContent", 
    "fill", 
    "finalize", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.fill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.showAnimatedDogTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (initBackgroundId=0, initEngravingId=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.showDogTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compID=-1, makeTopView=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.fill (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isInited (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.version (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **INHERITS** -> gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getSortedKeys (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._fillItems (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.fillGrid (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._fillSectionArray (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getVisibleComponents (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.updateComponentModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._createSection (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getDossier (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getCorrespondingCompModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.isDogTagEquipped (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._fillComponentModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer - **INHERITS** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillAnimatedDogTags (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.getInitialIndex (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillRequiredAchievement (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer._fillItemsArray (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onLuiRuleDogTagCompleted (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onDogTagDataChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__updatePrem (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onAnimatedDogTagClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onCountersUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onCustomizableDogTagClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__updateModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.getAnimatedDogTagType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.getCustomizableDogTagType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.customizableDogTag (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.animatedDogTag (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)