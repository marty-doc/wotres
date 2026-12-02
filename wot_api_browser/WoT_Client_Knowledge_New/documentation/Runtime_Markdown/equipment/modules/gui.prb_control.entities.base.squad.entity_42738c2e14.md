# gui.prb_control.entities.base.squad.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.squad.entity
- **Objects:** 350
- **Updated:** 2026-12-02 11:15:13

## Objects

### gui.prb_control.entities.base.squad.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/squad/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "IAppLoader", 
    "LOG_ERROR", 
    "R", 
    "REQ_CRITERIA", 
    "SelectResult", 
    "SquadActionsHandler", 
    "SquadActionsValidator", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadPermissions", 
    "SquadSettingsCtx", 
    "UnitEntity", 
    "UnitEntryPoint", 
    "VIEW_ALIAS", 
    "Vehicle", 
    "ViewKey", 
    "absolute_import", 
    "dependency", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.R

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

**Additional Topics:** XML and Game Configuration, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SelectResult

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

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Platform and System Integration

### gui.prb_control.entities.base.squad.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Platform and System Integration

### gui.prb_control.entities.base.squad.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_checkVehicleAmmo", 
    "_getTeamReady", 
    "_goToQueueUI", 
    "_isSquadHavePlayersInBattle", 
    "_loadWindow", 
    "_onKickedFromQueue", 
    "_setCreatorReady", 
    "_showInviteSentMessage", 
    "_updateSquadCtx", 
    "_validateUnitState", 
    "clear", 
    "execute", 
    "executeFini", 
    "executeInit", 
    "exitFromQueue", 
    "processInvites", 
    "setPlayerInfoChanged", 
    "setPlayersChanged", 
    "setUnitChanged", 
    "usersStorage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._checkVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._getTeamReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._isSquadHavePlayersInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotPlayer, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Events and Handlers

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._loadWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Events and Handlers

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._setCreatorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._showInviteSentMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._updateSquadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initCtx, squadCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._validateUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.executeFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.executeInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.processInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.setPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.setPlayersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.setUnitChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsValidator._createLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.SquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_SquadEntity__appLoader", 
    "_SquadEntity__clearCustomVehicleStates", 
    "_SquadEntity__resourceSplitter", 
    "_SquadEntity__showDefaultDialog", 
    "_buildPermissions", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_showUnitActionNames", 
    "_updateVehicleState", 
    "_vehicleStateCondition", 
    "canKeepMode", 
    "doSelectAction", 
    "fini", 
    "getSquadLevelBounds", 
    "hasLockedState", 
    "init", 
    "invalidateVehicleStates", 
    "isBalancedSquadEnabled", 
    "loadHangar", 
    "rejoin", 
    "setVehicle", 
    "showDialog", 
    "unit_onUnitRosterChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** Resources and Configuration, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.prb_control.entities.base.squad.entity.SquadEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.entity.SquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntity._updateVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.SquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.SquadEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntity.invalidateVehicleStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Security and Validation

### gui.prb_control.entities.base.squad.entity.SquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### gui.prb_control.entities.base.squad.entity.SquadEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.SquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.prb_control.entities.base.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.squad.entity.SquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "join", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.SquadSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SquadSettingsCtx__accountsToInvite", 
    "getAccountsToInvite", 
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Resources and Configuration

### gui.prb_control.entities.base.squad.entity.SquadSettingsCtx.getAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Resources and Configuration

### gui.prb_control.entities.base.squad.entity.SquadSettingsCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Resources and Configuration

### gui.prb_control.entities.base.squad.entity.SquadSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.UnitEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 100, 
  "attribute_names": [
    "_addClientUnitListeners", 
    "_assign", 
    "_buildPermissions", 
    "_clearVehicle", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createCooldownManager", 
    "_createRequestProcessor", 
    "_createRosterSettings", 
    "_createVehicelsWatcher", 
    "_doStartBattleRequest", 
    "_doStopBattleRequest", 
    "_getRequestHandlers", 
    "_getRequestProcessor", 
    "_getTimeLeftInIdle", 
    "_isInCoolDown", 
    "_reassign", 
    "_removeClientUnitListeners", 
    "_resetPlayerReadiness", 
    "_setReady", 
    "_setVehicle", 
    "_switchActionsValidator", 
    "_switchRosterSettings", 
    "_unassign", 
    "addListener", 
    "assign", 
    "changeComment", 
    "changeDivision", 
    "changeOpened", 
    "closeSlot", 
    "doAction", 
    "doAutoSearch", 
    "doBattleQueue", 
    "doLeadershipNotificationShown", 
    "exitFromQueue", 
    "fini", 
    "getCandidates", 
    "getCensoredComment", 
    "getComment", 
    "getConfirmDialogMeta", 
    "getCooldownTime", 
    "getExtra", 
    "getFlags", 
    "getID", 
    "getMembers", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayers", 
    "getReadyStates", 
    "getRoster", 
    "getRosterType", 
    "getShowLeadershipNotification", 
    "getSlotState", 
    "getStats", 
    "getUnit", 
    "getVehiclesInfo", 
    "giveLeadership", 
    "hasLockedState", 
    "init", 
    "initEvents", 
    "invite", 
    "isDynamic", 
    "isInQueue", 
    "isPlayerJoined", 
    "isVehiclesReadyToBattle", 
    "kick", 
    "leave", 
    "lock", 
    "rejoin", 
    "resetPlayerReadiness", 
    "resetPlayerState", 
    "restore", 
    "setPlayerReady", 
    "setReserve", 
    "setRostersSlots", 
    "setVehicle", 
    "setVehicleList", 
    "showGUI", 
    "togglePlayerReadyAction", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitFlagsChanged", 
    "unit_onUnitMembersListChanged", 
    "unit_onUnitPlayerAdded", 
    "unit_onUnitPlayerInfoChanged", 
    "unit_onUnitPlayerProfileVehicleChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitPlayerVehDictChanged", 
    "unit_onUnitPlayersListChanged", 
    "unit_onUnitReadyMaskChanged", 
    "unit_onUnitRosterChanged", 
    "unit_onUnitSearchFlagsChanged", 
    "unit_onUnitSettingChanged", 
    "unit_onUnitSizeChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged", 
    "validateLevels"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.UnitEntity.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.UnitEntity.setRostersSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.squad.entity.UnitEntity.setVehicleList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.VIEW_ALIAS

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

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.prb_control.entities.base.squad.entity.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Python API and Object Model

### gui.prb_control.entities.base.squad.entity.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.base.squad.entity.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Vehicles, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Vehicle Customization, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Statistics and Analytics, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Statistics and Analytics, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Localization and Text

### gui.prb_control.entities.base.squad.entity.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, File System and Packages, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, File System and Packages, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, File System and Packages, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Vehicles, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Vehicles, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Turrets and Guns

### gui.prb_control.entities.base.squad.entity.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Vehicle Customization, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, File System and Packages, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Ballistics and Shells, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Vehicle Customization, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Turrets and Guns

### gui.prb_control.entities.base.squad.entity.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.base.squad.entity.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.base.squad.entity.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Vehicle Customization, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Vehicle Customization, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Events and Handlers

### gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.entities.base.squad.entity.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.base.squad.entity.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.base.squad.entity.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Vehicle Customization, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Animation, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.squad.entity.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.base.squad.entity.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.base.squad.entity.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, File System and Packages, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.entity.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Resources and Configuration

### gui.prb_control.entities.base.squad.entity.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Ballistics and Shells, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Turrets and Guns

### gui.prb_control.entities.base.squad.entity.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Resources and Configuration

### gui.prb_control.entities.base.squad.entity.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.squad.entity.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.squad.entity.g_eventDispatcher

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

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.base.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler._setCreatorReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler._validateUnitState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler._onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler.setPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler._checkVehicleAmmo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler.processInvites (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler._updateSquadCtx (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler.setUnitChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler.clear (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler._loadWindow (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler._getTeamReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler.setPlayersChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler._showInviteSentMessage (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.typeDescr (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasTurrets (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.roleLabel (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.radio (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.lastCrew (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._getShortInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isGroupReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isLocked (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.roleActions (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.consumables (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.settings (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.gun (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.initCrew (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getAnchors (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.clanLock (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.optDevices (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.postProgression (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.tags (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._buildCrew (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.searchableUserName (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isSelected (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.mayRent (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.miscAttrs (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.setOutfits (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isEvent (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isPurchased (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.chassis (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.bonuses (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._compare (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.buyPrices (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.canSell (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isWotPlus (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.turret (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isInBattle (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.lock (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isCollectible (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.type (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.engine (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isInUnit (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.iconContour (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.battleBoosters (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.repairCost (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.setupLayouts (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getMechanics (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.discountPercentage (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasConsumables (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isScout (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.restorePrice (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.longUserName (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isXPToTman (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.setCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasStyle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.typeUserName (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.clearCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isFavorite (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.iconSmall (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasLockMode (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isObserver (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.unlockedBy (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.canTradeIn (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isExternalRent (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isBroken (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.crew (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isRented (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isSecret (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.rentCompensation (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.name (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.level (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.canTradeOff (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getRentPackage (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isPremium (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.groupIDs (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isTelecom (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isUnique (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.health (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.invID (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isRentable (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasShells (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._getDescriptor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isFullyElite (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.modules (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.outfits (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.iconUnique (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.minRentDuration (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getShopIcon (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.xp (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.shells (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isDisabled (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.mayRestore (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isCrewFull (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAlive (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.compactDescr (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.battleAbilities (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isElite (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.fuelTank (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.fullDescription (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.rentPackages (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.copyCrew (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.crewIndices (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._sortByType (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.hasCrew (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.modelState (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.role (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isModeHidden (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.minRentPrice (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.icon (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.userName (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.installPostProgression (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.shortUserName (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prb_control.entities.base.squad.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadSettingsCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.setRostersSlots (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.setVehicleList (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getReadyStates (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._reassign (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._doStopBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._removeClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getSlotState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.initEvents (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.isDynamic (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.doBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.changeOpened (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.kick (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitReadyMaskChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getCooldownTime (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.invite (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getExtra (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getPlayers (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._assign (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._clearVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.setReserve (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getStats (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.giveLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.changeComment (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._createRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._getRequestHandlers (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._createVehicelsWatcher (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getCensoredComment (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.changeDivision (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.lock (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._getRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._switchActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getMembers (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getShowLeadershipNotification (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.togglePlayerReadyAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.closeSlot (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._doStartBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getCandidates (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getRosterType (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._setReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.addListener (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._addClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._unassign (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.doAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.validateLevels (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.doLeadershipNotificationShown (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._switchRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.getUnit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._getTimeLeftInIdle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._setVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity._resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.UnitEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.base.squad.entity.SquadPermissions - **INHERITS** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SquadPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.SquadPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.changeSpace (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.createBattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.attachCursor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.fini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.createLobby (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.detachCursor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.showLobby (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.syncCursor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.init (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.getApp (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.handleKey (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.entity.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)