# frontline.gui.prb_control.entities.epic_battle_training.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/frontline.gui.prb_control.entities.epic_battle_training.entity
- **Objects:** 178
- **Updated:** 2026-12-02 10:59:18

## Objects

### frontline.gui.prb_control.entities.epic_battle_training.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "EpicBattleTrainingEntity", 
    "EpicBattleTrainingEntryPoint", 
    "EpicBattleTrainingIntroEntity", 
    "EpicBattleTrainingIntroEntryPoint", 
    "EpicBattleTrainingIntroPermissions", 
    "EpicBattleTrainingLimits", 
    "EpicBattleTrainingListRequester", 
    "EpicBattleTrainingPermissions", 
    "EpicTrainingSettingsCtx", 
    "FUNCTIONAL_FLAG", 
    "LOG_ERROR", 
    "LegacyEntity", 
    "LegacyEntryPoint", 
    "LegacyIntroEntity", 
    "LegacyIntroEntryPoint", 
    "LoadGuiImplViewEvent", 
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
    "TrainingActionsValidator", 
    "TrainingIntroActionsValidator", 
    "VIEW_ALIAS", 
    "ValidationResult", 
    "ViewEventType", 
    "absolute_import", 
    "account_helpers", 
    "cooldown", 
    "decodeRoster", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_eventDispatcher", 
    "legacy_storage_getter", 
    "lmap", 
    "partial", 
    "prb_getters", 
    "prb_items", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_EpicBattleTrainingEntity__enterTrainingRoom", 
    "_EpicBattleTrainingEntity__handleViewLoad", 
    "_EpicBattleTrainingEntity__loadEvents", 
    "_EpicBattleTrainingEntity__onPlayerReady", 
    "_EpicBattleTrainingEntity__onSettingChanged", 
    "_EpicBattleTrainingEntity__prb_onPlayerGroupChanged", 
    "_createActionsValidator", 
    "_setPlayerReady", 
    "assign", 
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
    "resetPlayerState", 
    "showGUI", 
    "swapBetweenTeam", 
    "swapInTeam"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._EpicBattleTrainingEntity__enterTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._EpicBattleTrainingEntity__handleViewLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._EpicBattleTrainingEntity__onPlayerReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._EpicBattleTrainingEntity__onSettingChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._EpicBattleTrainingEntity__prb_onPlayerGroupChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, prevRoster, roster, group, actorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.changeArenaVoip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.changeSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.changeUserObserverStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.getRosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.getTeamLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.hasGUIPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.prb_onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.swapBetweenTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.swapInTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntryPoint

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntryPoint.canCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntryPoint"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntryPoint"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntryPoint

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroPermissions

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingLimits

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "UPDATE_LIST_TIMEOUT", 
    "_EpicBattleTrainingListRequester__pe_onPrebattlesListReceived", 
    "_EpicBattleTrainingListRequester__request", 
    "_EpicBattleTrainingListRequester__setTimeout", 
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IPrbListRequester"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester._EpicBattleTrainingListRequester__pe_onPrebattlesListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType, count, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester._EpicBattleTrainingListRequester__request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester._EpicBattleTrainingListRequester__setTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions.canChangeSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions.canStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions.isCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_EpicTrainingSettingsCtx__arenaTypeID", 
    "_EpicTrainingSettingsCtx__roundLen", 
    "areSettingsChanged", 
    "fetch", 
    "getArenaTypeID", 
    "getRoundLen", 
    "isArenaTypeIDChanged", 
    "isRoundLenChanged", 
    "setArenaTypeID", 
    "setRoundLen"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.areSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.fetch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.getArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.getRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.isArenaTypeIDChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.isRoundLenChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.setArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.setRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roundLen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.FUNCTIONAL_FLAG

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._getPlayersStateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosterKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._getRoleByDatabaseID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._processValidationResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._setPlayerNotReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._setTeamNotReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._setTeamReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getPlayerInfoByDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getPlayerTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getRoles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getRosterKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.isCommander

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Crew and Skills, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.kickPlayer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, prevRoster, roster, actorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, propertyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onRosterReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.sendInvites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.setLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.setPlayerState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.setTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.swapTeams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity._onListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.LoadGuiImplViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_ALIASES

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION.getVehClassTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION.inVehClassLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, search)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_ROSTER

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_ROSTER.getRange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_ROSTER"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_SETTING_NAME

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_TYPE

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.REQUEST_TYPE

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx.doVehicleValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx"
}

**Additional Topics:** Client-Server Communication, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.doVehicleValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.getLastErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.isReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.setErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.TrainingActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingIntroActionsValidator"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.TrainingIntroActionsValidator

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.VIEW_ALIAS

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

**Additional Topics:** User Interface, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.ViewEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DESTROY_GUI_IMPL_VIEW", 
    "DESTROY_VIEW", 
    "LOAD_GUI_IMPL_VIEW", 
    "LOAD_VIEW", 
    "LOAD_VIEWS_CHAIN", 
    "PRELOAD_VIEW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.decodeRoster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.g_currentVehicle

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.g_eventDispatcher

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.legacy_storage_getter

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline.gui.prb_control.entities.epic_battle_training.entity.partial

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic_battle_training.entity.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

## Relationships

- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester - **INHERITS** -> gui.prb_control.entities.base.requester.IPrbListRequester (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester._EpicBattleTrainingListRequester__pe_onPrebattlesListReceived (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester._EpicBattleTrainingListRequester__setTimeout (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester.start (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester.stop (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester._EpicBattleTrainingListRequester__request (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingListRequester.request (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntryPoint - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntryPoint.create (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntryPoint.canCreate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.TrainingActionsValidator - **INHERITS** -> frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingIntroActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity._createActionsValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity.getPermissions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity.doSelectAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity.doAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntity._goToHangar (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_ROSTER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_ROSTER - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint.join (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint.select (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntryPoint.create (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity - **IMPORTS** -> gui.prb_control.entities.base.cooldown (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity._LegacyEntity (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.swapTeams (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._setPlayerNotReady (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onPropertyUpdated (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.kickPlayer (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onPlayerAdded (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._setTeamReady (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._getRoleByDatabaseID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onKickedFromQueue (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onSettingUpdated (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getLimits (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getTeamState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onPlayerRosterChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onPlayerRemoved (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getConfirmDialogMeta (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._processValidationResult (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.setTeamState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onRosterReceived (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getBonusType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getPlayerInfoByDbID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._setPlayerReady (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.setPlayerState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getPlayerInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.hasLockedState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.isPlayerJoined (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.resetPlayerState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getEntityType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.setLimits (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._getPlayersStateStats (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getPermissions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getRoles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getPlayerTeam (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._createActionsValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.sendInvites (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.leave (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getProps (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.isCommander (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.getRosterKey (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.prb_onTeamStatesReceived (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity._setTeamNotReady (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyEntity.assign (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.areSettingsChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.isArenaTypeIDChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.setArenaTypeID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.isRoundLenChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.getRoundLen (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.getArenaTypeID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.fetch (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicTrainingSettingsCtx.setRoundLen (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- frontline.gui.prb_control.entities.epic_battle_training.entity - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingLimits - **INHERITS** -> gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.ViewEventType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.legacy_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint.join (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint.select (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint.makeDefCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntryPoint.create (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LoadGuiImplViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity._LegacyEntity (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity.leave (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity._onListReceived (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity.getEntityType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity.getPermissions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity.getConfirmDialogMeta (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.LegacyIntroEntity.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions.isCreator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions.canCreateSquad (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions.canChangeSetting (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions.canStartBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingPermissions.canChangeVehicle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity - **IMPORTS** -> gui.prb_control.items.prb_items (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult._make (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult.isProcessed (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult._replace (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult._asdict (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SelectResult.newEntry (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic_battle_training.entity.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.resetPlayerState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._EpicBattleTrainingEntity__onPlayerReady (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.changeSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._EpicBattleTrainingEntity__handleViewLoad (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.getTeamLimits (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.doSelectAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.swapInTeam (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.changeArenaVoip (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._createActionsValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.hasGUIPage (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.swapBetweenTeam (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.changeUserObserverStatus (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._EpicBattleTrainingEntity__enterTrainingRoom (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._EpicBattleTrainingEntity__prb_onPlayerGroupChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.doAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.showGUI (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._setPlayerReady (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity._EpicBattleTrainingEntity__onSettingChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.assign (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingEntity.getRosters (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroPermissions.canCreateSquad (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx.getRequestType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx.doVehicleValidation (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx.getVehicleInventoryID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerObserverStateCtx.isObserver (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.TrainingIntroActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_SETTING_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult.restriction (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult._make (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult.isValid (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult.ctx (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult._replace (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.entity.ValidationResult._asdict (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EpicBattleTrainingIntroEntryPoint - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.entity.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)