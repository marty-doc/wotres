# gui.prestige.prestige_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prestige.prestige_helpers
- **Objects:** 199
- **Updated:** 2026-12-02 11:15:52

## Objects

### gui.prestige.prestige_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prestige/prestige_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "AccountSettings", 
    "DEFAULT_PRESTIGE", 
    "EMPTY_GRADE_ID", 
    "EventNotificationCommand", 
    "GUI_START_BEHAVIOR", 
    "GuiSettingsBehavior", 
    "IItemsCache", 
    "ILobbyContext", 
    "INotificationWindowController", 
    "ISettingsCore", 
    "MAX_GRADE_ID", 
    "NotificationEvent", 
    "PrestigeGrade", 
    "PrestigeLevelGrade", 
    "PrestigeVehiclesDossiersCut", 
    "VIEW_ALIAS", 
    "WindowNotificationCommand", 
    "_COMPLEX_GRADES", 
    "_INVALID_GRADE_NUMBER", 
    "_MAX_SUB_GRADE_NUMBER", 
    "_MIN_SUB_GRADE_NUMBER", 
    "_SIMPLE_GRADES", 
    "_gradeIDtoGradeUIMap", 
    "_logger", 
    "dependency", 
    "fillPrestigeEmblemModel", 
    "g", 
    "getCurrentGrade", 
    "getCurrentProgress", 
    "getMilestones", 
    "getNextGradeLevel", 
    "getSortedGrades", 
    "getVehicleAchievedMilestones", 
    "getVehiclePrestige", 
    "getVehiclePrestigeMap", 
    "hasVehiclePrestige", 
    "isFirstEntryNotificationShown", 
    "isOnboardingViewed", 
    "logging", 
    "mapGradeIDToUI", 
    "namedtuple", 
    "needShowPrestigeMilestonesRewardWindow", 
    "needShowPrestigeRewardWindow", 
    "openRewardScreens", 
    "prestigePointsToXP", 
    "s", 
    "setFirstEntryNotificationShown", 
    "setOnboardingViewed", 
    "showPrestigeMilestoneAchivedWindow", 
    "showPrestigeOnboardingWindow", 
    "showPrestigeRewardWindow", 
    "showPrestigeVehicleStats", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.AccountSettings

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

### gui.prestige.prestige_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.prestige.prestige_helpers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.prestige.prestige_helpers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.prestige.prestige_helpers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.prestige.prestige_helpers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.DEFAULT_PRESTIGE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "currentLevel", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "remainingPoints", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.EMPTY_GRADE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.EventNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_EventNotificationCommand__event", 
    "execute", 
    "fini", 
    "getEvent", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.prestige.prestige_helpers.EventNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.EventNotificationCommand"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.prestige.prestige_helpers.EventNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.EventNotificationCommand"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.prestige.prestige_helpers.EventNotificationCommand.getEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.EventNotificationCommand"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.prestige.prestige_helpers.EventNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.EventNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Social Features and Communication

### gui.prestige.prestige_helpers.EventNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.EventNotificationCommand"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.prestige.prestige_helpers.GUI_START_BEHAVIOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

GUI_START_BEHAVIOR

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.GuiSettingsBehavior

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.IItemsCache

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

### gui.prestige.prestige_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.prestige.prestige_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.prestige.prestige_helpers.ILobbyContext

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

### gui.prestige.prestige_helpers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.prestige.prestige_helpers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.prestige.prestige_helpers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.prestige.prestige_helpers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prestige.prestige_helpers.INotificationWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.prestige.prestige_helpers.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Matchmaker and Matchmaking, Social Features and Communication

### gui.prestige.prestige_helpers.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.prestige.prestige_helpers.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.prestige.prestige_helpers.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.prestige.prestige_helpers.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.prestige.prestige_helpers.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.prestige.prestige_helpers.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.prestige.prestige_helpers.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.prestige.prestige_helpers.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.prestige.prestige_helpers.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.prestige.prestige_helpers.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.prestige.prestige_helpers.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.prestige.prestige_helpers.ISettingsCore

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prestige.prestige_helpers.MAX_GRADE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

21

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.NotificationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_args", 
    "_kwargs", 
    "_method", 
    "isEventSet"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.prestige.prestige_helpers.NotificationEvent.isEventSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.NotificationEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.prestige.prestige_helpers.PrestigeGrade

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_PrestigeGrade(level, prestigeMarkID, main)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "level", 
    "main", 
    "prestigeMarkID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.PrestigeGrade._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.PrestigeGrade"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.PrestigeGrade._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _PrestigeGrade object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.PrestigeGrade"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.PrestigeGrade._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _PrestigeGrade object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.PrestigeGrade"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.PrestigeGrade.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.PrestigeGrade"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.PrestigeGrade.main

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.PrestigeGrade"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.PrestigeGrade.prestigeMarkID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.PrestigeGrade"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.PrestigeLevelGrade

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BRONZE", 
    "ENAMEL", 
    "GOLD", 
    "IRON", 
    "MAXIMUM", 
    "SILVER", 
    "UNDEFINED", 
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

### gui.prestige.prestige_helpers.PrestigeLevelGrade._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.PrestigeLevelGrade"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PrestigeVehiclesDossiersCut(currentLevel, remainingPoints)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currentLevel", 
    "remainingPoints"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PrestigeVehiclesDossiersCut object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PrestigeVehiclesDossiersCut object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut.currentLevel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut.remainingPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut"
}

**Additional Topics:** User Interface, Vehicles

### gui.prestige.prestige_helpers.VIEW_ALIAS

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

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.WindowNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prestige.prestige_helpers.WindowNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prestige.prestige_helpers.WindowNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prestige.prestige_helpers.WindowNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prestige.prestige_helpers.WindowNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prestige.prestige_helpers.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prestige.prestige_helpers._INVALID_GRADE_NUMBER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers._MAX_SUB_GRADE_NUMBER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers._MIN_SUB_GRADE_NUMBER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prestige.prestige_helpers.fillPrestigeEmblemModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, level, vehCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prestige.prestige_helpers.g

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.getCurrentGrade

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentLvl, vehCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.getCurrentProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.getMilestones

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.getNextGradeLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentLevel, vehCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.getSortedGrades

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.getVehicleAchievedMilestones

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.prestige.prestige_helpers.getVehiclePrestige

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.prestige.prestige_helpers.getVehiclePrestigeMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.prestige.prestige_helpers.hasVehiclePrestige

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.prestige.prestige_helpers.isFirstEntryNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prestige.prestige_helpers.isOnboardingViewed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.mapGradeIDToUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gradeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.needShowPrestigeMilestonesRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD, level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.prestige.prestige_helpers.needShowPrestigeRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD, oldLvl, newLvl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.prestige.prestige_helpers.openRewardScreens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.prestige.prestige_helpers.prestigePointsToXP

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.s

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "__objclass__", 
      "type": "enum.EnumMeta"
    }, 
    {
      "name": "_value_", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_name_", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.impl.gen.view_models.views.lobby.prestige.prestige_emblem_model.PrestigeLevelGrade"
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.setFirstEntryNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prestige.prestige_helpers.setOnboardingViewed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.showPrestigeMilestoneAchivedWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD, level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.showPrestigeOnboardingWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prestige.prestige_helpers.showPrestigeRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.prestige.prestige_helpers.showPrestigeVehicleStats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.prestige.prestige_helpers - **EXPOSES_RUNTIME_INSTANCE** -> gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut (Instance found in module global namespace)
- gui.prestige.prestige_helpers.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prestige.prestige_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.prestige.prestige_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.INotificationWindowController.lock (Runtime class dictionary)
- gui.prestige.prestige_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.INotificationWindowController.clear (Runtime class dictionary)
- gui.prestige.prestige_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.prestige.prestige_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.prestige.prestige_helpers.INotificationWindowController - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.prestige.prestige_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.INotificationWindowController.unlock (Runtime class dictionary)
- gui.prestige.prestige_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.INotificationWindowController.append (Runtime class dictionary)
- gui.prestige.prestige_helpers.INotificationWindowController - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.prestige.prestige_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.prestige.prestige_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.prestige.prestige_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut.currentLevel (Runtime property descriptor)
- gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut._make (Runtime class dictionary)
- gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut._replace (Runtime class dictionary)
- gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut._asdict (Runtime class dictionary)
- gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut.remainingPoints (Runtime property descriptor)
- gui.prestige.prestige_helpers.NotificationEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prestige.prestige_helpers.NotificationEvent - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.NotificationEvent.isEventSet (Runtime class dictionary)
- gui.prestige.prestige_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.prestige.prestige_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prestige.prestige_helpers.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.prestige.prestige_helpers.WindowNotificationCommand - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.WindowNotificationCommand.execute (Runtime class dictionary)
- gui.prestige.prestige_helpers.WindowNotificationCommand - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.WindowNotificationCommand.init (Runtime class dictionary)
- gui.prestige.prestige_helpers.WindowNotificationCommand - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.WindowNotificationCommand.fini (Runtime class dictionary)
- gui.prestige.prestige_helpers.WindowNotificationCommand - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.WindowNotificationCommand.getWindow (Runtime class dictionary)
- gui.prestige.prestige_helpers.EventNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.prestige.prestige_helpers.EventNotificationCommand - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.EventNotificationCommand.execute (Runtime class dictionary)
- gui.prestige.prestige_helpers.EventNotificationCommand - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.EventNotificationCommand.init (Runtime class dictionary)
- gui.prestige.prestige_helpers.EventNotificationCommand - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.EventNotificationCommand.getEvent (Runtime class dictionary)
- gui.prestige.prestige_helpers.EventNotificationCommand - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.EventNotificationCommand.fini (Runtime class dictionary)
- gui.prestige.prestige_helpers.EventNotificationCommand - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.EventNotificationCommand.getWindow (Runtime class dictionary)
- gui.prestige.prestige_helpers - **EXPOSES_RUNTIME_INSTANCE** -> gui.impl.gen.view_models.views.lobby.prestige.prestige_emblem_model.PrestigeLevelGrade (Instance found in module global namespace)
- gui.prestige.prestige_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prestige.prestige_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prestige.prestige_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.IItemsCache.items (Runtime property descriptor)
- gui.prestige.prestige_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prestige.prestige_helpers.IItemsCache - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.IItemsCache.update (Runtime class dictionary)
- gui.prestige.prestige_helpers.IItemsCache - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.prestige.prestige_helpers.IItemsCache - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.IItemsCache.init (Runtime class dictionary)
- gui.prestige.prestige_helpers.IItemsCache - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prestige.prestige_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.convert (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.prestige.prestige_helpers.AccountSettings - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.prestige.prestige_helpers.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.ISettingsCore.isReady (Runtime property descriptor)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.applySetting (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.fini (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.packSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.clear (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.init (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.getSetting (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.ISettingsCore.storages (Runtime property descriptor)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.ISettingsCore.options (Runtime property descriptor)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.applySettings (Runtime class dictionary)
- gui.prestige.prestige_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.prestige.prestige_helpers.PrestigeLevelGrade - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.prestige.prestige_helpers.PrestigeLevelGrade - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.PrestigeLevelGrade._member_type_ (Runtime class dictionary)
- gui.prestige.prestige_helpers.GuiSettingsBehavior - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prestige.prestige_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.prestige.prestige_helpers.PrestigeGrade - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prestige.prestige_helpers.PrestigeGrade - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.PrestigeGrade.level (Runtime property descriptor)
- gui.prestige.prestige_helpers.PrestigeGrade - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.PrestigeGrade._make (Runtime class dictionary)
- gui.prestige.prestige_helpers.PrestigeGrade - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.PrestigeGrade._replace (Runtime class dictionary)
- gui.prestige.prestige_helpers.PrestigeGrade - **DECLARES_METHOD** -> gui.prestige.prestige_helpers.PrestigeGrade._asdict (Runtime class dictionary)
- gui.prestige.prestige_helpers.PrestigeGrade - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.PrestigeGrade.main (Runtime property descriptor)
- gui.prestige.prestige_helpers.PrestigeGrade - **DECLARES_PROPERTY** -> gui.prestige.prestige_helpers.PrestigeGrade.prestigeMarkID (Runtime property descriptor)
- gui.prestige.prestige_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)