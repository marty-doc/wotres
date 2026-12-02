# gui.impl.lobby.personal_missions_30.views_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.personal_missions_30.views_helpers
- **Objects:** 265
- **Updated:** 2026-12-02 11:12:56

## Objects

### gui.impl.lobby.personal_missions_30.views_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/personal_missions_30/views_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 95, 
  "attribute_names": [
    "AccountSettings", 
    "AdditionalMissionType", 
    "AssemblingType", 
    "BannerState", 
    "ConditionsConfig", 
    "GUI_SETTINGS", 
    "IEventsCache", 
    "IHangarGuiController", 
    "IItemsCache", 
    "ISettingsCore", 
    "MAX_DAILY_QUESTS_PM_POINTS", 
    "MAX_DETAIL_ID", 
    "MAX_NEWBIE_DAILY_QUESTS_PM_POINTS", 
    "MISSIONS_ROLES_TO_CATEGORIES", 
    "NEWBIES_QUESTS_PASS_TOKEN", 
    "OperationState", 
    "OperationStatus", 
    "OrderedDict", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "PMCardConditionsFormatter", 
    "PM_BRANCH", 
    "PM_POINTS_TOKEN", 
    "PersonalMission3", 
    "PersonalMission4", 
    "PersonalMissionsPointsTokensBonus", 
    "RewardsType", 
    "STAGES_CONFIG", 
    "SoundGroups", 
    "States", 
    "StatesGroup", 
    "URLMacros", 
    "VIEW_ALIAS", 
    "_vehDetailsSortKey", 
    "absolute_import", 
    "adisp_process", 
    "canOpenOperationPage", 
    "checkPM4FirstEntrance", 
    "dependency", 
    "findFirst", 
    "first", 
    "firstUnclaimedOperation", 
    "getBranchByOperationId", 
    "getBranchSortedPmOperations", 
    "getBranchesSortedPmOperations", 
    "getCheckedPMPointsKey", 
    "getCurrentOperationLastInstalledDetail", 
    "getDetailNameByToken", 
    "getDetailedOperationStatus", 
    "getMainRewardInfo", 
    "getMissionConfigData", 
    "getNextNotStartedOperation", 
    "getOperationBannerState", 
    "getOperationStatus", 
    "getPMInstalledVehDetails", 
    "getPersonalMissionData", 
    "getPersonalMissionsURL", 
    "getQuestsByOperationsChains", 
    "getRegularQuestsPMPoints", 
    "getStageNumberByDetailId", 
    "getSuitableVehicles", 
    "getVehicleDetails", 
    "hasAssemblingVideo", 
    "isAllOperationQuestsCompleted", 
    "isBranchesStarted", 
    "isIntroShown", 
    "isOperationAvailableByVehicles", 
    "isPM4BannerAnimationShown", 
    "isPM4BannerAvailable", 
    "isPMCampaignsStarted", 
    "isVehDetailInstalled", 
    "itertools", 
    "listvalues", 
    "markIntroShown", 
    "markPM4BannerAnimationShown", 
    "namedtuple", 
    "openInfoPageScreen", 
    "setForceLeavePM3State", 
    "setPMInstalledVehDetails", 
    "setPersonalMissionData", 
    "setVideoOverlayOff", 
    "setVideoOverlayOn", 
    "shared_events", 
    "showBrowserOverlayView", 
    "showPM30OperationAssemblingVideoWindow", 
    "showRewardVehicleInHangar", 
    "showStageAssemblingVideo", 
    "typing", 
    "wasOperationActivatedBefore"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Vehicles

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Vehicles

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Vehicles

### gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.AdditionalMissionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DAILY", 
    "WEEKLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.AdditionalMissionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AdditionalMissionType"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.AssemblingType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FADE", 
    "VIDEO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.AssemblingType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.AssemblingType"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.BannerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMPLETED", 
    "COMPLETED_WITH_HONOR", 
    "DEFAULT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.BannerState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.BannerState"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ConditionsConfig(maxProgressValue, allQuestsRequired, questsDetails)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "allQuestsRequired", 
    "maxProgressValue", 
    "questsDetails"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ConditionsConfig object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ConditionsConfig object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig.allQuestsRequired

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig.maxProgressValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig.questsDetails

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.GUI_SETTINGS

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController"
}

### gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.MAX_DAILY_QUESTS_PM_POINTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.MAX_DETAIL_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.MAX_NEWBIE_DAILY_QUESTS_PM_POINTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.NEWBIES_QUESTS_PASS_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ndq_pass

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.OperationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVE", 
    "AVAILABLE", 
    "COMPLETED", 
    "COMPLETED_WITH_HONORS", 
    "LOCKED", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.OperationState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OperationState"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.OperationStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "AVAILABLE", 
    "CAMPAIGN_FINISHED", 
    "COMPLETED", 
    "NEXT_OPERATION_AVAILABLE", 
    "NOT_ALL_COMPLETED", 
    "NOT_ALL_COMPLETED_WITH_HONOR", 
    "PAUSED", 
    "PRECEDING_OPERATION_NOT_COMPLETED", 
    "REQUIRES_VEHICLE", 
    "VEHICLE_IS_IN_BATTLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.OperationStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OperationStatus"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.PERSONAL_MISSION_3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

PERSONAL_MISSION_3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.PERSONAL_MISSION_4

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

PERSONAL_MISSION_4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.PMCardConditionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.personal_progress.formatters.DetailedProgressFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.PM_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.PM_POINTS_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.PersonalMission3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHECKED_PM3_POINTS", 
    "INTRO", 
    "INTRO_OP_10", 
    "INTRO_OP_8", 
    "INTRO_OP_9", 
    "LAST_FULL_COMPLETED_OP", 
    "PART_NO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.PersonalMission4

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CHECKED_PM4_POINTS", 
    "INTRO_OP_11", 
    "OPERATION_SHOWN", 
    "PART_NO", 
    "PM_BANNER_ANIMATION_KEY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_format", 
    "formatValue", 
    "getTooltip", 
    "getUserName", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.RewardsType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CAMPAIGN", 
    "MAIN", 
    "OPERATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.views_helpers.RewardsType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.RewardsType"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.views_helpers.States

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "HANGAR_FILTERED_OFF", 
    "HANGAR_FILTERED_ON", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "VIDEO_OVERLAY_OFF", 
    "VIDEO_OVERLAY_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.StatesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "HANGAR_FILTERED", 
    "HANGAR_PLACE", 
    "HANGAR_PLACE_BATTLE_PASS", 
    "HANGAR_PLACE_TASKS", 
    "OVERLAY_HANGAR_GENERAL", 
    "VIDEO_OVERLAY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.URLMacros"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.URLMacros"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.URLMacros"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.URLMacros"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.views_helpers.URLMacros"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.VIEW_ALIAS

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers._vehDetailsSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDetail)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.impl.lobby.personal_missions_30.views_helpers.canOpenOperationPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.checkPM4FirstEntrance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.firstUnclaimedOperation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operations)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.getBranchByOperationId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.getBranchSortedPmOperations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.getBranchesSortedPmOperations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.getCheckedPMPointsKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (branchID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.getCurrentOperationLastInstalledDetail

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.getDetailNameByToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.getDetailedOperationStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.getMainRewardInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation, allOperations, rewardType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.views_helpers.getMissionConfigData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mission)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.views_helpers.getNextNotStartedOperation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentOperation, isAdditionalOperation, operations)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.getOperationBannerState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.getOperationStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.getPMInstalledVehDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.getPersonalMissionData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.getPersonalMissionsURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.getQuestsByOperationsChains

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (branchNames)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.getRegularQuestsPMPoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.getStageNumberByDetailId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (detailId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.getSuitableVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.views_helpers.getVehicleDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.views_helpers.hasAssemblingVideo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operationID, stageNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.isAllOperationQuestsCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.isBranchesStarted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*branches)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.isIntroShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intro, branchID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.isOperationAvailableByVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Vehicles

### gui.impl.lobby.personal_missions_30.views_helpers.isPM4BannerAnimationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.isPM4BannerAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.isPMCampaignsStarted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.isVehDetailInstalled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lastInstalledDetail, detail)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.markIntroShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (introKey, branchID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.markPM4BannerAnimationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.openInfoPageScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.views_helpers.setForceLeavePM3State

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.setPMInstalledVehDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.setPersonalMissionData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.personal_missions_30.views_helpers.setVideoOverlayOff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.setVideoOverlayOn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.showPM30OperationAssemblingVideoWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.showRewardVehicleInHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.views_helpers.showStageAssemblingVideo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operationID, stageNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_missions_30.views_helpers.wasOperationActivatedBefore

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

## Relationships

- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.PMCardConditionsFormatter - **INHERITS** -> gui.server_events.personal_progress.formatters.DetailedProgressFormatter (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.BannerState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.BannerState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.BannerState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OperationState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.OperationState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OperationState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig._make (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig.maxProgressValue (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig.allQuestsRequired (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig._replace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig._asdict (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.ConditionsConfig.questsDetails (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.PersonalMission4 - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.AssemblingType - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.AssemblingType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.AssemblingType - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AssemblingType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.PersonalMission3 - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.sfController (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.StatesGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AdditionalMissionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.AdditionalMissionType - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AdditionalMissionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.views_helpers - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.impl.lobby.personal_missions_30.views_helpers.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.OperationStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.OperationStatus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.OperationStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.views_helpers.RewardsType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.RewardsType - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.RewardsType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus.getTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus._format (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.PersonalMissionsPointsTokensBonus.getUserName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.URLMacros.parse (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.URLMacros.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.URLMacros.hasMarcos (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.views_helpers.URLMacros._replace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.views_helpers.States - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.views_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)