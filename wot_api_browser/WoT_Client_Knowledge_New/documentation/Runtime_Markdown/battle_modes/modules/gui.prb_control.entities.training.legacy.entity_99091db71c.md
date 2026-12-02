# gui.prb_control.entities.training.legacy.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.prb_control.entities.training.legacy.entity
- **Objects:** 187
- **Updated:** 2026-12-02 11:15:37

## Objects

### gui.prb_control.entities.training.legacy.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/training/legacy/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "BaseVehiclesWatcher", 
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "LOG_ERROR", 
    "LegacyEntity", 
    "LegacyEntryPoint", 
    "LegacyIntroEntity", 
    "LegacyIntroEntryPoint", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_RESTRICTION", 
    "PREBATTLE_ROSTER", 
    "PREBATTLE_SETTING_NAME", 
    "PREBATTLE_TYPE", 
    "REQUEST_TYPE", 
    "SelectResult", 
    "SetPlayerObserverStateCtx", 
    "SetPlayerStateCtx", 
    "SystemMessages", 
    "TrainingActionsValidator", 
    "TrainingEntity", 
    "TrainingEntryPoint", 
    "TrainingIntroActionsValidator", 
    "TrainingIntroEntity", 
    "TrainingIntroEntryPoint", 
    "TrainingIntroPermissions", 
    "TrainingLimits", 
    "TrainingListRequester", 
    "TrainingPermissions", 
    "TrainingSettingsCtx", 
    "ValidationResult", 
    "account_helpers", 
    "cooldown", 
    "decodeRoster", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "getTrainingRoomHandler", 
    "legacy_storage_getter", 
    "messages", 
    "partial", 
    "prb_getters", 
    "prb_items", 
    "typing"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_BaseVehiclesWatcher__compareVehStateByPriority", 
    "_BaseVehiclesWatcher__itemsCache", 
    "_BaseVehiclesWatcher__setCustomStates", 
    "_VEH_STATE_PRIORITIES", 
    "_clearCustomsStates", 
    "_getUnsuitableVehicles", 
    "_getUnsuitableVehiclesBase", 
    "_getVehiclesCustomStates", 
    "_update", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._clearCustomsStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._getUnsuitableVehiclesBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._getVehiclesCustomStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.FUNCTIONAL_FLAG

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "_createActionsValidator", 
    "_getPlayersStateStats", 
    "_getRoleByDatabaseID", 
    "_processValidationResult", 
    "_setPlayerNotReady", 
    "_setPlayerReady", 
    "_setTeamNotReady", 
    "_setTeamReady", 
    "assign", 
    "fini", 
    "getBonusType", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getID", 
    "getLimits", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayerInfoByDbID", 
    "getPlayerTeam", 
    "getProps", 
    "getRoles", 
    "getRosterKey", 
    "getSettings", 
    "getTeamState", 
    "hasLockedState", 
    "init", 
    "isCommander", 
    "isPlayerJoined", 
    "kickPlayer", 
    "leave", 
    "prb_onKickedFromQueue", 
    "prb_onPlayerAdded", 
    "prb_onPlayerRemoved", 
    "prb_onPlayerRosterChanged", 
    "prb_onPlayerStateChanged", 
    "prb_onPropertyUpdated", 
    "prb_onRosterReceived", 
    "prb_onSettingUpdated", 
    "prb_onTeamStatesReceived", 
    "resetPlayerState", 
    "sendInvites", 
    "setLimits", 
    "setPlayerState", 
    "setTeamState", 
    "swapTeams"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity._LegacyEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._getPlayersStateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosterKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._getRoleByDatabaseID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._processValidationResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._setPlayerNotReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._setTeamNotReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._setTeamReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPlayerInfoByDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPlayerTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getRoles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getRosterKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.isCommander

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.kickPlayer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, prevRoster, roster, actorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, propertyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onRosterReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.sendInvites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.setLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.setPlayerState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.setTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.swapTeams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "join", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_onListReceived", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "init", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity._LegacyEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity._onListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION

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

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION.getVehClassTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION.inVehClassLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, search)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_ROSTER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_ROSTER.getRange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.PREBATTLE_ROSTER"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_SETTING_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ARENA_TYPE_ID", 
    "ARENA_VOIP_CHANNELS", 
    "BATTLES_LIMIT", 
    "BATTLE_TYPE", 
    "COMMENT", 
    "CREATOR", 
    "CURRENT_USER_STATUS", 
    "DEFAULT_ROSTER", 
    "DESTROY_IF_CREATOR_OUT", 
    "DIVISION", 
    "EXTRA_DATA", 
    "IS_OPENED", 
    "LIMITS", 
    "ROUND_LENGTH", 
    "START_TIME", 
    "SWITCH_TEAMS", 
    "VEHICLE_LOCK_MODE", 
    "WINNER_IF_DRAW", 
    "WINS_LIMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.SelectResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectResult(isProcessed, newEntry)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SetPlayerObserverStateCtx__isObserver", 
    "doVehicleValidation", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isObserver"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.doVehicleValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx"
}

**Additional Topics:** Client-Server Communication, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SetPlayerStateCtx__errorString", 
    "_SetPlayerStateCtx__isInitial", 
    "_SetPlayerStateCtx__isReadyState", 
    "doVehicleValidation", 
    "getLastErrorString", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isInitial", 
    "isReadyState", 
    "onResponseReceived", 
    "setErrorString", 
    "silently"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.doVehicleValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.getLastErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.isReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.setErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.training.legacy.actions_validator.TrainingIntroActionsValidator"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_TrainingEntity__enterTrainingRoom", 
    "_TrainingEntity__onPlayerReady", 
    "_TrainingEntity__onSettingChanged", 
    "_TrainingEntity__updateTrainingLimits", 
    "_TrainingEntity__updateVehiclesWatcher", 
    "_TrainingEntity__validateStatus", 
    "_createActionsValidator", 
    "_setPlayerReady", 
    "_validateStatusIfModeChanged", 
    "assign", 
    "canPlayerDoAction", 
    "changeArenaGui", 
    "changeArenaVoip", 
    "changeSettings", 
    "changeUserObserverStatus", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getRosters", 
    "getTeamLimits", 
    "hasGUIPage", 
    "init", 
    "prb_onPlayerStateChanged", 
    "prb_onPropertyUpdated", 
    "resetPlayerState", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__enterTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__onPlayerReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__onSettingChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__updateTrainingLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__updateVehiclesWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__validateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._validateStatusIfModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeArenaGui

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeArenaVoip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeUserObserverStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.getRosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.getTeamLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.hasGUIPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.prb_onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.prb_onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, propertyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "canCreate", 
    "create"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint.canCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingIntroActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_createActionsValidator", 
    "_goToHangar", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingIntroPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingIntroPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.limits.LimitsCollection"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "UPDATE_LIST_TIMEOUT", 
    "_TrainingListRequester__pe_onPrebattlesListReceived", 
    "_TrainingListRequester__request", 
    "_TrainingListRequester__setTimeout", 
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IPrbListRequester"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester._TrainingListRequester__pe_onPrebattlesListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType, count, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingListRequester"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester._TrainingListRequester__request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingListRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester._TrainingListRequester__setTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingListRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingListRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingListRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingListRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "canChangeSetting", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canStartBattle", 
    "isCreator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canChangeSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingPermissions"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingPermissions.isCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_TrainingSettingsCtx__arenaTypeID", 
    "_TrainingSettingsCtx__isDevBattle", 
    "_TrainingSettingsCtx__roundLen", 
    "areSettingsChanged", 
    "fetch", 
    "getArenaTypeID", 
    "getRoundLen", 
    "isArenaTypeIDChanged", 
    "isDevBattle", 
    "isRoundLenChanged", 
    "setArenaTypeID", 
    "setRoundLen"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.areSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.fetch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.getArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.getRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.isArenaTypeIDChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.isDevBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.isRoundLenChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.setArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.setRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roundLen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.ValidationResult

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.ValidationResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.ValidationResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.ValidationResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.entity.ValidationResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.entity.ValidationResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.entity.ValidationResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.decodeRoster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.g_currentVehicle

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.training.legacy.entity.getTrainingRoomHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.training.legacy.entity.legacy_storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.entity.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.prb_control.entities.training.legacy.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.training.legacy.entity.TrainingLimits - **INHERITS** -> gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingActionsValidator - **INHERITS** -> gui.prb_control.entities.training.legacy.actions_validator.TrainingIntroActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.prb_onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__onSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeArenaGui (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeSettings (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.getTeamLimits (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__onPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeArenaVoip (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__validateStatus (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.hasGUIPage (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeUserObserverStatus (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity._validateStatusIfModeChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__updateVehiclesWatcher (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.init (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity._setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__updateTrainingLimits (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__enterTrainingRoom (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntity.getRosters (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester - **INHERITS** -> gui.prb_control.entities.base.requester.IPrbListRequester (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingListRequester._TrainingListRequester__request (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingListRequester._TrainingListRequester__pe_onPrebattlesListReceived (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingListRequester.start (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingListRequester.stop (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingListRequester.request (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingListRequester._TrainingListRequester__setTimeout (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity - **IMPORTS** -> gui.prb_control.formatters.messages (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.training.legacy.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.training.legacy.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.isObserver (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_ROSTER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_ROSTER - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.areSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.isArenaTypeIDChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.setArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx - **DECLARES_PROPERTY** -> gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.isDevBattle (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.isRoundLenChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.getRoundLen (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.getArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.fetch (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.setRoundLen (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity - **IMPORTS** -> gui.prb_control.entities.base.cooldown (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity._LegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.swapTeams (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity._setPlayerNotReady (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.kickPlayer (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity._setTeamReady (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity._getRoleByDatabaseID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onSettingUpdated (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getLimits (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getTeamState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.init (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity._processValidationResult (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.setTeamState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onRosterReceived (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPlayerInfoByDbID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity._setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.setPlayerState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.setLimits (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity._getPlayersStateStats (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getRoles (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getSettings (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.sendInvites (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getProps (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.getRosterKey (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onTeamStatesReceived (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity._setTeamNotReady (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint.canCreate (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntryPoint - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingIntroPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._update (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._getUnsuitableVehiclesBase (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._clearCustomsStates (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_SETTING_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.init (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.training.legacy.entity.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.entity.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.training.legacy.entity.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.entity.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.training.legacy.entity.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.entity.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.legacy_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingPermissions.isCreator (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canChangeSetting (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canStartBattle (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity - **IMPORTS** -> gui.prb_control.items.prb_items (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity._LegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity._onListReceived (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.init (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)