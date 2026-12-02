# gui.prb_control.entities.base.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/gui.prb_control.entities.base.entity
- **Objects:** 102
- **Updated:** 2026-12-02 11:15:05

## Objects

### gui.prb_control.entities.base.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BaseActionsValidator", 
    "BasePrbEntity", 
    "BasePrbEntryPoint", 
    "BaseScheduler", 
    "CTRL_ENTITY_TYPE", 
    "FUNCTIONAL_FLAG", 
    "IActionsValidator", 
    "IListenersCollection", 
    "IPrbPermissions", 
    "LOG_ERROR", 
    "NotSupportedActionsValidator", 
    "NotSupportedEntity", 
    "NotSupportedEntryPoint", 
    "PrbFunctionalFlags", 
    "QUEUE_TYPE", 
    "SelectResult", 
    "ValidationResult", 
    "adisp_process", 
    "g_eventDispatcher", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BaseActionsValidator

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BaseActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BaseActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.entity.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BaseActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_BasePrbEntity__showDefaultDialog", 
    "_createActionsValidator", 
    "_createCooldownManager", 
    "_createScheduler", 
    "_goToHangar", 
    "canDoActionWithoutVehicle", 
    "canInvite", 
    "canKeepMode", 
    "canPlayerDoAction", 
    "canSwitch", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getConfirmDialogMeta", 
    "getCtrlType", 
    "getEntityType", 
    "getID", 
    "getIntroType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "invalidate", 
    "isActive", 
    "isCommander", 
    "isInCoolDown", 
    "isInQueue", 
    "isPlayerJoined", 
    "leave", 
    "rejoin", 
    "request", 
    "resetCoolDown", 
    "resetPlayerState", 
    "restore", 
    "setCoolDown", 
    "showDialog", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator", 
    "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.entity.BasePrbEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity._createCooldownManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.prb_control.entities.base.entity.BasePrbEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.prb_control.entities.base.entity.BasePrbEntity.canDoActionWithoutVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.entity.BasePrbEntity.canInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.base.entity.BasePrbEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.canSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.entity.BasePrbEntity.getCtrlType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.getIntroType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.entity.BasePrbEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.entity.BasePrbEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.entity.BasePrbEntity.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.isCommander

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.entity.BasePrbEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.resetCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.prb_control.entities.base.entity.BasePrbEntity.setCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType, coolDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.entity.BasePrbEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "canCreate", 
    "canJoin", 
    "configure", 
    "create", 
    "isVisualOnly", 
    "join", 
    "makeDefCtx", 
    "select", 
    "setAccountsToInvite", 
    "setExtData", 
    "setKeepCurrentView"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.canCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.canJoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.isVisualOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.setAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.setExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.setKeepCurrentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keepCurrentView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.entity.BaseScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.prb_control.entities.base.entity.BaseScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BaseScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.prb_control.entities.base.entity.BaseScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.BaseScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.prb_control.entities.base.entity.CTRL_ENTITY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.FUNCTIONAL_FLAG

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.IActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "canPlayerDoAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.IActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.IActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.IListenersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addMutualListeners", 
    "removeListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.entity.IListenersCollection.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.IListenersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.entity.IListenersCollection.addMutualListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mutualListeners)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.IListenersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.entity.IListenersCollection.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.IListenersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.entity.IPrbPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad", 
    "canExitFromQueue", 
    "canSendInvite", 
    "hasSquadArrow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.entity.IPrbPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.IPrbPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.entity.IPrbPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.IPrbPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.entity.IPrbPermissions.canExitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.IPrbPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.entity.IPrbPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.IPrbPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.entity.IPrbPermissions.hasSquadArrow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.IPrbPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.entity.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.NotSupportedActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.NotSupportedActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.NotSupportedActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.NotSupportedEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createActionsValidator", 
    "_goToHangar"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntity", 
    "gui.shared.utils.listeners_collection.IListenersCollection"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.NotSupportedEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.NotSupportedEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.NotSupportedEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.NotSupportedEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.prb_control.entities.base.entity.NotSupportedEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "create", 
    "join"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.NotSupportedEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.NotSupportedEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.NotSupportedEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.NotSupportedEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.PrbFunctionalFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_entityFlags", 
    "_modeFlags", 
    "getEntityFlags", 
    "getFunctionalFlags", 
    "getModeFlags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.PrbFunctionalFlags.getEntityFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.PrbFunctionalFlags.getFunctionalFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.PrbFunctionalFlags.getModeFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.entity.SelectResult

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.prb_control.entities.base.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.prb_control.entities.base.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.entity.ValidationResult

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.entity.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.ValidationResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.entity.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.ValidationResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.entity.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.entity.ValidationResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.entity.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.entity.ValidationResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.entity.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.entity.ValidationResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.entity.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.entity.ValidationResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.entity.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.prb_control.entities.base.entity.g_eventDispatcher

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.base.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.base.entity.PrbFunctionalFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.entity.PrbFunctionalFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.PrbFunctionalFlags.getFunctionalFlags (Runtime class dictionary)
- gui.prb_control.entities.base.entity.PrbFunctionalFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.PrbFunctionalFlags.getEntityFlags (Runtime class dictionary)
- gui.prb_control.entities.base.entity.PrbFunctionalFlags - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.PrbFunctionalFlags.getModeFlags (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint.setExtData (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint.configure (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint.isVisualOnly (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint.canJoin (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint.setKeepCurrentView (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint.canCreate (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.entity.IActionsValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.entity.IActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.IActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BaseScheduler - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.prb_control.entities.base.entity.BaseScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BaseScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BaseScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BaseScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.base.entity.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.entity.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.entity.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.base.entity.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.entity.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.entity.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.base.entity.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.entity.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.base.entity.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.entity.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.base.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.base.entity.NotSupportedActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.entity.NotSupportedActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.NotSupportedActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.entity.NotSupportedEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.entity.NotSupportedEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.NotSupportedEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.entity.NotSupportedEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.NotSupportedEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IPrbPermissions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.entity.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.IPrbPermissions.hasSquadArrow (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.IPrbPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.IPrbPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.IPrbPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.IPrbPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.entity.BasePrbEntity - **INHERITS** -> gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.invalidate (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.resetCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.canSwitch (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.canInvite (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.isActive (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.setCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.getIntroType (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.canDoActionWithoutVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.request (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BasePrbEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.entity.NotSupportedEntity - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntity (Runtime class __bases__)
- gui.prb_control.entities.base.entity.NotSupportedEntity - **INHERITS** -> gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.base.entity.NotSupportedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.NotSupportedEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.entity.NotSupportedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.NotSupportedEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.base.entity.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.entity.IListenersCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.entity.IListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.IListenersCollection.addListener (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.IListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.IListenersCollection.removeListener (Runtime class dictionary)
- gui.prb_control.entities.base.entity - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prb_control.entities.base.entity.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.entity.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.entity.BaseActionsValidator._validate (Runtime class dictionary)