# gui.prb_control.entities.mapbox.pre_queue.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.mapbox.pre_queue.actions_validator
- **Objects:** 95
- **Updated:** 2026-12-02 11:15:24

## Objects

### gui.prb_control.entities.mapbox.pre_queue.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/mapbox/pre_queue/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "CurrentVehicleActionsValidator", 
    "ILobbyContext", 
    "IMapboxController", 
    "MapboxActionsValidator", 
    "MapboxStateValidator", 
    "MapboxVehicleValidator", 
    "PREBATTLE_RESTRICTION", 
    "PRE_QUEUE_RESTRICTION", 
    "PreQueueActionsValidator", 
    "ValidationResult", 
    "dependency", 
    "g_currentVehicle"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.CurrentVehicleActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.CurrentVehicleActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.CurrentVehicleActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Progression and Economy

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Progression and Economy

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxStateValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxStateValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxStateValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate", 
    "validateForMapbox"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator.validateForMapbox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, search)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ValidationResult(isValid, restriction, ctx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.actions_validator.g_currentVehicle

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

## Relationships

- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.isActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.showSurvey (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.IMapboxController.surveyManager (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxStateValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxStateValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxStateValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.CurrentVehicleActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.CurrentVehicleActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.CurrentVehicleActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxVehicleValidator.validateForMapbox (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.MapboxActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)