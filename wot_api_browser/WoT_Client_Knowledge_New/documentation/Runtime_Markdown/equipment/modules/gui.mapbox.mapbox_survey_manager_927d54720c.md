# gui.mapbox.mapbox_survey_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.mapbox.mapbox_survey_manager
- **Objects:** 100
- **Updated:** 2026-12-02 11:14:35

## Objects

### gui.mapbox.mapbox_survey_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/mapbox/mapbox_survey_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "AlternativeQuestion", 
    "MAPBOX_SURVEYS", 
    "MapboxSurveyManager", 
    "QuestionType", 
    "SoftException", 
    "_logger", 
    "findFirst", 
    "findQuestionById", 
    "first", 
    "getSurvey", 
    "logging", 
    "operator", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.mapbox.mapbox_survey_manager.AccountSettings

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

### gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.mapbox.mapbox_survey_manager.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.mapbox.mapbox_survey_manager.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.mapbox.mapbox_survey_manager.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_AlternativeQuestion__isSynchronizedAnswers", 
    "_AlternativeQuestion__questionId", 
    "_alternatives", 
    "clear", 
    "getAlternative", 
    "getAlternatives", 
    "getConditions", 
    "getDependedQuestions", 
    "getLinkedQuestionId", 
    "getQuestionId", 
    "getQuestionType", 
    "isReadyToShow", 
    "isSyncronizedAnswers", 
    "selectAlternative"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.IQuestion"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getAlternative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getAlternatives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getDependedQuestions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getLinkedQuestionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getQuestionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getQuestionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.isReadyToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.isSyncronizedAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.selectAlternative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.MAPBOX_SURVEYS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

mapbox_surveys

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_MapboxSurveyManager__clearSavedAnswers", 
    "_MapboxSurveyManager__currentQuestionIdx", 
    "_MapboxSurveyManager__findQuestionToShow", 
    "_MapboxSurveyManager__isShownAllQuestions", 
    "_MapboxSurveyManager__mapId", 
    "_MapboxSurveyManager__processLinkedAnswers", 
    "_MapboxSurveyManager__questions", 
    "_MapboxSurveyManager__surveyData", 
    "_MapboxSurveyManager__surveyGroup", 
    "canContinue", 
    "clearSurvey", 
    "fini", 
    "getCurrentQuestionIdx", 
    "getMapId", 
    "getNextQuestion", 
    "getPreviousQuestion", 
    "getQuestion", 
    "getSelectedAnswers", 
    "getSurveyData", 
    "getSurveyGroup", 
    "getTotalQuestionsCount", 
    "resetSurvey", 
    "saveAnswers", 
    "startSurvey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__clearSavedAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questionsGlobalIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__findQuestionToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__isShownAllQuestions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__processLinkedAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData, question, newAnswers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.canContinue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.clearSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getCurrentQuestionIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getMapId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getNextQuestion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getPreviousQuestion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getQuestion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getSelectedAnswers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getSurveyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getSurveyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getTotalQuestionsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.resetSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.saveAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questionId, answers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.startSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.QuestionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ALTERNATIVE", 
    "IMAGE", 
    "INTERACTIVE_MAP", 
    "MULTIPLE_CHOICE", 
    "TABLE", 
    "TEXT", 
    "UNDEFINED", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.QuestionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_manager.QuestionType"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.mapbox.mapbox_survey_manager._logger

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

### gui.mapbox.mapbox_survey_manager.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.findQuestionById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qId, questions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_manager.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_manager.getSurvey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, surveyId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.mapbox.mapbox_survey_manager.QuestionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.mapbox.mapbox_survey_manager.QuestionType - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.QuestionType._member_type_ (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__isShownAllQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getMapId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__clearSavedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.fini (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getSurveyData (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__processLinkedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__findQuestionToShow (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getNextQuestion (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getPreviousQuestion (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getCurrentQuestionIdx (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getQuestion (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.resetSurvey (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getSelectedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.saveAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getSurveyGroup (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.canContinue (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.startSurvey (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getTotalQuestionsCount (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.clearSurvey (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion - **INHERITS** -> gui.mapbox.mapbox_survey_helper.IQuestion (Runtime class __bases__)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AlternativeQuestion.isSyncronizedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getAlternatives (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getAlternative (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AlternativeQuestion.selectAlternative (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AlternativeQuestion.isReadyToShow (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getConditions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getDependedQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getLinkedQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AlternativeQuestion.clear (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.mapbox.mapbox_survey_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_manager - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getNotifications (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.setManualData (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings._getValue (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.setCounters (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getFavorites (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.clearCache (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getCounters (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.setNotifications (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings._readSection (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings._readUserSection (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getFilter (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.setSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.rebindKey (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.convert (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.setFavorites (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.setFilter (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getManualData (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings._setValue (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_manager.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)