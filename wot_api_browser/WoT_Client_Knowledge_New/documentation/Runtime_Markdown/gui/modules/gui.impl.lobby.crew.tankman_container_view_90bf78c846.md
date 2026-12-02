# gui.impl.lobby.crew.tankman_container_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.tankman_container_view
- **Objects:** 270
- **Updated:** 2026-12-02 11:11:33

## Objects

### gui.impl.lobby.crew.tankman_container_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/tankman_container_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "AccountSettings", 
    "BaseCrewView", 
    "CREW_SKINS_VIEWED", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IGuiLoader", 
    "IItemsCache", 
    "IPersonalTab", 
    "IS_FROM_ESCAPE_PARAM", 
    "NAMES", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "OrderedDict", 
    "PersonalDataView", 
    "PersonalFileView", 
    "R", 
    "REQ_CRITERIA", 
    "ServiceRecordView", 
    "TABS", 
    "TabsId", 
    "TankmanContainerTabModel", 
    "TankmanContainerView", 
    "TankmanContainerViewModel", 
    "VehicleSkillPreviewParamsPresenter", 
    "ViewFlags", 
    "ViewSettings", 
    "dependency", 
    "fillVehicleInfo", 
    "g_currentVehicle", 
    "showChangeCrewMember", 
    "typing"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Controls and Input, Resources and Configuration

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tankman_container_view.BaseCrewView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_onLoading", 
    "_setBackButtonLabel", 
    "_updateViewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.BaseCrewView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.BaseCrewView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.BaseCrewView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.BaseCrewView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.BaseCrewView._setBackButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.BaseCrewView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.BaseCrewView._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.BaseCrewView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.CREW_SKINS_VIEWED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

crew_skins_viewed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.GUI_ITEM_TYPE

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.tankman_container_view.IItemsCache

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IPersonalTab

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IPersonalTab.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IPersonalTab"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IPersonalTab.onStopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IPersonalTab"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.IS_FROM_ESCAPE_PARAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isFromEscape

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.NO_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.NO_TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillCrewSkins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillDocumentCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, card, cardId, icon, firstname, lastname)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillDocuments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillSelectedCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, card)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillSkinCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, card, crewSkin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__isTankmanLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onCardSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onFilterStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onNewCardViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onResetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__unEquipCrewSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView.onStopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "TITLE", 
    "_PersonalFileView__appLoader", 
    "_PersonalFileView__clearAnimationData", 
    "_PersonalFileView__hasPendingRefresh", 
    "_PersonalFileView__isAnimationShowing", 
    "_PersonalFileView__onDisconnected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_finalize", 
    "_getComponents", 
    "_getContext", 
    "_getEvents", 
    "_getInteractionControllerCls", 
    "hideContent", 
    "itemsCache", 
    "onChangeTankman", 
    "onStopAnimations", 
    "refresh", 
    "setAnimationInProgress", 
    "showContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ContainerBase", 
    "gui.impl.lobby.crew.personal_case.IPersonalTab", 
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._PersonalFileView__clearAnimationData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._PersonalFileView__onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getInteractionControllerCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.hideContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.onStopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.setAnimationInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.showContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.R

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

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Crew and Skills, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "TITLE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_getComponents", 
    "_getContext", 
    "_getInteractionControllerCls", 
    "createToolTipContent", 
    "onChangeTankman", 
    "onStopAnimations", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ContainerBase", 
    "gui.impl.lobby.crew.personal_case.IPersonalTab", 
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._getComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView"
}

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._getInteractionControllerCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.onStopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TABS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TabsId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "PERSONAL_DATA", 
    "PERSONAL_FILE", 
    "SERVICE_RECORD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getCounter", 
    "getId", 
    "getTitle", 
    "setCounter", 
    "setId", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.getCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.setCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "_TankmanContainerView__changeTab", 
    "_TankmanContainerView__createTab", 
    "_TankmanContainerView__getNewSkinsAmount", 
    "_TankmanContainerView__onAccountSettingsChanging", 
    "_TankmanContainerView__selectTankman", 
    "_TankmanContainerView__stopAnimations", 
    "_TankmanContainerView__updateNewSkinsCounter", 
    "_TankmanContainerView__updateTabs", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_activeTab", 
    "_createdTabs", 
    "_fillViewModel", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_isAnimationEnabled", 
    "_isContentHidden", 
    "_onClose", 
    "_onEmptySlotAutoSelect", 
    "_onEmptySlotClick", 
    "_onFocus", 
    "_onLoading", 
    "_onSkinsUpdate", 
    "_onTabChange", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "_setBackButtonLabel", 
    "_setWidgets", 
    "_tankmanInvID", 
    "currentTabId", 
    "gui", 
    "itemsCache", 
    "onTabChanged", 
    "paramsView", 
    "setAnimationInProgress", 
    "toggleContentVisibility", 
    "updateTTCWithSkillName", 
    "updateTabId", 
    "updateTankmanId", 
    "vehicleID", 
    "viewModel", 
    "widgetAutoSelectSlot"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__changeTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__createTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__getNewSkinsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__onAccountSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__selectTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__stopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__updateNewSkinsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Statistics and Analytics, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__updateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onEmptySlotAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onEmptySlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onSkinsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onTabChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onTankmanSlotAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onTankmanSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._setBackButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._setWidgets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.currentTabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.setAnimationInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.toggleContentVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Detection and Visibility, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.updateTTCWithSkillName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.updateTabId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.updateTankmanId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.widgetAutoSelectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getBackButtonLabel", 
    "getBackground", 
    "getCurrentTabId", 
    "getNation", 
    "getTabs", 
    "getTabsType", 
    "getVehicleInfoType", 
    "onTabChange", 
    "setBackButtonLabel", 
    "setBackground", 
    "setCurrentTabId", 
    "setNation", 
    "setTabs", 
    "vehicleInfo"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getBackButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getCurrentTabId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getVehicleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setBackButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setCurrentTabId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.vehicleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getComparator", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "updateForSkill"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter"
  ]
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables

### gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter._getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables

### gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter._isAdditionalValueEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables

### gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter._isExtraParamEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables

### gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter.updateForSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables

### gui.impl.lobby.crew.tankman_container_view.ViewFlags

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewFlags"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ViewSettings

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tankman_container_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tankman_container_view.fillVehicleInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.tankman_container_view.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tankman_container_view.showChangeCrewMember

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.crew.tankman_container_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TabsId - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.IPersonalTab - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.IPersonalTab - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.IPersonalTab.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IPersonalTab - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.IPersonalTab.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.setCounter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.getId (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.getCounter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.setId (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.BaseCrewView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.BaseCrewView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.BaseCrewView._setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.BaseCrewView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.BaseCrewView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewView (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onClose (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onTabChange (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__getNewSkinsAmount (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__stopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.currentTabId (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.widgetAutoSelectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.updateTankmanId (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__createTab (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onSkinsUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.updateTabId (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__updateNewSkinsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.setAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__changeTab (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.toggleContentVisibility (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.updateTTCWithSkillName (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__selectTankman (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onEmptySlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__updateTabs (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView - **INHERITS** -> gui.impl.lobby.container_views.base.components.ContainerBase (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView - **INHERITS** -> gui.impl.lobby.crew.personal_case.IPersonalTab (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setTabs (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getBackground (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getCurrentTabId (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setBackground (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setCurrentTabId (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getTabs (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter - **INHERITS** -> gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter._getComparator (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter.updateForSkill (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.impl.lobby.crew.tankman_container_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.tankman_container_view - **EXPOSES_RUNTIME_INSTANCE** -> BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **INHERITS** -> gui.impl.lobby.crew.personal_case.IPersonalTab (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onNewCardViewed (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__isTankmanLocked (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillSelectedCard (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillSkinCard (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._clear (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__unEquipCrewSkin (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillCrewSkins (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillDocumentCard (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onCardSelected (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillDocuments (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalDataView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **INHERITS** -> gui.impl.lobby.container_views.base.components.ContainerBase (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **INHERITS** -> gui.impl.lobby.crew.personal_case.IPersonalTab (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView.showContent (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView._PersonalFileView__onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView._PersonalFileView__clearAnimationData (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView.setAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.PersonalFileView.hideContent (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tankman_container_view.AccountSettings.setSessionSettings (Runtime class dictionary)