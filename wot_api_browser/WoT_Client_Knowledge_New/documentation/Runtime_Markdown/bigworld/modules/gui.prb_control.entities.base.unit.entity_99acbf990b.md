# gui.prb_control.entities.base.unit.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/gui.prb_control.entities.base.unit.entity
- **Objects:** 350
- **Updated:** 2026-12-02 11:15:16

## Objects

### gui.prb_control.entities.base.unit.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/unit/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "BasePrbEntity", 
    "BasePrbEntryPoint", 
    "BaseUnitEntity", 
    "BigWorld", 
    "CTRL_ENTITY_TYPE", 
    "ClientUnit", 
    "DynamicRosterSettings", 
    "FUNCTIONAL_FLAG", 
    "IItemsCache", 
    "INV_ID_CLEAR_VEHICLE", 
    "IUnitIntroListener", 
    "IUnitListener", 
    "IUnitPermissions", 
    "JoinUnitModeCtx", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "ListenersCollection", 
    "NotSupportedActionsValidator", 
    "REQUEST_COOLDOWN", 
    "REQ_CRITERIA", 
    "SetReadyUnitCtx", 
    "SetVehicleUnitCtx", 
    "SoftException", 
    "TYPE_CHECKING", 
    "UNIT_ROLE", 
    "UNIT_SLOT", 
    "UnitActionsHandler", 
    "UnitActionsValidator", 
    "UnitBrowserEntity", 
    "UnitBrowserEntryPoint", 
    "UnitCooldownManager", 
    "UnitEntity", 
    "UnitEntryPoint", 
    "UnitIntroEntity", 
    "UnitIntroEntryPoint", 
    "UnitIntroPermissions", 
    "UnitPermissions", 
    "UnitRequestProcessor", 
    "UnitVehiclesWatcher", 
    "VEHICLE_CLASS_INDICES", 
    "ValidationResult", 
    "_UnitEntity", 
    "_UnitIntroEntity", 
    "_UnitIntroEntryPoint", 
    "account_helpers", 
    "cgi", 
    "core_vehicles", 
    "dependency", 
    "findFirst", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "g_playerEvents", 
    "g_prbCtrlEvents", 
    "lobbyHeaderNavigationPossibleCheck", 
    "passCensor", 
    "prb_getters", 
    "rally_dialog_meta", 
    "settings", 
    "time", 
    "time_utils", 
    "unit_items"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity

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

### gui.prb_control.entities.base.unit.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.unit.entity.BasePrbEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity._createCooldownManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.prb_control.entities.base.unit.entity.BasePrbEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.canDoActionWithoutVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.canInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.canSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getCtrlType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getIntroType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.isCommander

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.resetCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.setCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType, coolDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint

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

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.canCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.canJoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.isVisualOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.setAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.setExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.setKeepCurrentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keepCurrentView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "doLeadershipNotificationShown", 
    "fini", 
    "getCandidates", 
    "getCensoredComment", 
    "getComment", 
    "getCtrlType", 
    "getExtra", 
    "getFlags", 
    "getMembers", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayers", 
    "getReadyStates", 
    "getRoster", 
    "getRosterSettings", 
    "getRosterType", 
    "getShowLeadershipNotification", 
    "getSlotState", 
    "getSlotsIterator", 
    "getStats", 
    "getUnit", 
    "getUnitFullData", 
    "getVehiclesInfo", 
    "init", 
    "initEvents", 
    "invalidateSelectedVehicles", 
    "validateLevels"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.doLeadershipNotificationShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getCandidates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getCensoredComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getCtrlType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getExtra

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getFlags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getMembers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getPlayers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getReadyStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getRoster

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getRosterType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getShowLeadershipNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getSlotState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getSlotsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgrID, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getUnitFullData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.initEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.invalidateSelectedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.validateLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.unit.entity.CTRL_ENTITY_TYPE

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

### gui.prb_control.entities.base.unit.entity.DynamicRosterSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_extractSettings"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.UnitRosterSettings"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.DynamicRosterSettings._extractSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.DynamicRosterSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.IItemsCache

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.INV_ID_CLEAR_VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.IUnitIntroListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onUnitAutoSearchFinished", 
    "onUnitAutoSearchStarted", 
    "onUnitAutoSearchSuccess", 
    "onUnitBrowserErrorReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitAutoSearchFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitIntroListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitAutoSearchStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitIntroListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitAutoSearchSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, acceptDelta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitIntroListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitBrowserErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitIntroListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerNoLongerCreator", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitSettingChanged", 
    "onUnitSizeChanged", 
    "onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitCurfewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerBecomeCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerNoLongerCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerOnlineStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerProfileVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerRolesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, pPermissions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerVehDictChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitRejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitSearchFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vInfos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "canAssignToSlot", 
    "canChangeClosedSlots", 
    "canChangeComment", 
    "canChangeConsumables", 
    "canChangeLeadership", 
    "canChangeRosters", 
    "canChangeUnitState", 
    "canKick", 
    "canLead", 
    "canReassignToSlot", 
    "canSetReady", 
    "canSetVehicle", 
    "canStartAutoSearch", 
    "canStartBattleQueue", 
    "canStealLeadership", 
    "canStopAutoSearch", 
    "canStopBattleQueue", 
    "isCommander"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canAssignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeClosedSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canLead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canReassignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canSetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canSetVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStartAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStartBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStealLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStopAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStopBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.JoinUnitModeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.JoinUnitModeCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.JoinUnitModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prb_control.entities.base.unit.entity.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.NotSupportedActionsValidator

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

### gui.prb_control.entities.base.unit.entity.NotSupportedActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.NotSupportedActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SetVehicleUnitCtx__vehInvID", 
    "_SetVehicleUnitCtx__vehTypeCD", 
    "getRequestType", 
    "getVehInvID", 
    "getVehTypeCD", 
    "setReady"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx.getVehInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx.getVehTypeCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.SoftException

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prb_control.entities.base.unit.entity.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UNIT_ROLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_REMOVE_MEMBERS", 
    "AUTO_SEARCH", 
    "CAN_LEAD", 
    "CAN_USE_BOOST_EQUIPMENTS", 
    "CAN_USE_EXTRA_EQUIPMENTS", 
    "CHANGE_LEADERSHIP", 
    "CHANGE_ROSTER", 
    "COMMANDER_UPDATES", 
    "CREATOR", 
    "DEFAULT", 
    "INVITED", 
    "INVITE_KICK_PLAYERS", 
    "IN_ARENA", 
    "IN_AUTO_SEARCH", 
    "LEGIONARY", 
    "MANAGER", 
    "NON_IDLE", 
    "NO_LEGIONARY_CANDIDATES", 
    "OFFLINE", 
    "PRE_ARENA", 
    "SELF_ONLY", 
    "SELF_UNLOCKED", 
    "SOCIAL_ROLES", 
    "START_STOP_BATTLE"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UNIT_SLOT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ANY", 
    "REMOVE"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_canDoAutoSearch", 
    "execute", 
    "executeFini", 
    "executeInit"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsHandler._canDoAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsHandler.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsHandler.executeFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsHandler.executeInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator", 
    "getLevelsValidator", 
    "getPlayerValidator", 
    "getSlotsValidator", 
    "getStateValidator", 
    "getVehiclesValidator", 
    "validateStateToStartBattle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createPlayerValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getPlayerValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator.validateStateToStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitBrowserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "canKeepMode", 
    "getBrowser", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitBrowserEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitBrowserEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitBrowserEntity.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitBrowserEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getDefaultCoolDown"
  ], 
  "bases": [
    "gui.prb_control.entities.base.cooldown.PrbCooldownManager"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._addClientUnitListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.base.unit.entity.UnitEntity._assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitEntity._clearVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._createCooldownManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._createRequestProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.UnitEntity._createVehicelsWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._doStartBattleRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, flags, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.unit.entity.UnitEntity._doStopBattleRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.unit.entity.UnitEntity._getRequestHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.base.unit.entity.UnitEntity._getRequestProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._getTimeLeftInIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._reassign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._removeClientUnitListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.base.unit.entity.UnitEntity._resetPlayerReadiness

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._setReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitEntity._switchActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity._switchRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.UnitEntity._unassign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.changeComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.changeDivision

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.changeOpened

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.closeSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.doAutoSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.doBattleQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.doLeadershipNotificationShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.base.unit.entity.UnitEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.UnitEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getCandidates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getCensoredComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.unit.entity.UnitEntity.getCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getExtra

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.base.unit.entity.UnitEntity.getFlags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getMembers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitEntity.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getPlayers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getReadyStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getRoster

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.UnitEntity.getRosterType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.UnitEntity.getShowLeadershipNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.base.unit.entity.UnitEntity.getSlotState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitEntity.giveLeadership

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.initEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.invite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.base.unit.entity.UnitEntity.isDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.UnitEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.isVehiclesReadyToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.kick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.lock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.resetPlayerReadiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.prb_control.entities.base.unit.entity.UnitEntity.setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.setReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.setRostersSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.UnitEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitEntity.setVehicleList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevFlags, nextFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerProfileVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerVehDictChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitReadyMaskChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMask, nextMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitSearchFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitEntity.validateLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.unit.entity.UnitEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_doCreate", 
    "create", 
    "join", 
    "select", 
    "setAccountsToInvite"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitEntryPoint.setAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.base.unit.entity.UnitIntroEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitIntroEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitIntroPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitIntroPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitIntroPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitIntroPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitIntroPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "canAssignToSlot", 
    "canChangeClosedSlots", 
    "canChangeComment", 
    "canChangeConsumables", 
    "canChangeLeadership", 
    "canChangeRosters", 
    "canChangeUnitState", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canKick", 
    "canLead", 
    "canReassignToSlot", 
    "canSendInvite", 
    "canSetReady", 
    "canSetVehicle", 
    "canStartAutoSearch", 
    "canStartBattleQueue", 
    "canStealLeadership", 
    "canStopAutoSearch", 
    "canStopBattleQueue", 
    "isCommander"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canAssignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeClosedSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canLead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canReassignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canSetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canSetVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canStartAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canStartBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canStealLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canStopAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canStopBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitPermissions.isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_UnitRequestProcessor__entity", 
    "_UnitRequestProcessor__requests", 
    "_onResponseReceived", 
    "_sendNextRequest", 
    "_sendRequest", 
    "doRawRequest", 
    "doRequest", 
    "doRequestChain", 
    "fini", 
    "init", 
    "unitMgr_onUnitErrorReceived", 
    "unitMgr_onUnitResponseReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor._onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor._sendNextRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor._sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, methodName, chain, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.doRawRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.doRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.doRequestChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.unitMgr_onUnitErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, unitMgrID, errorCode, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.unitMgr_onUnitResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_UnitVehiclesWatcher__onIgrRoomChanged", 
    "_UnitVehiclesWatcher__onRentUpdated", 
    "_UnitVehiclesWatcher__onVehiclesUpdated", 
    "fini", 
    "igrCtrl", 
    "init", 
    "itemsCache", 
    "rentals", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher._UnitVehiclesWatcher__onIgrRoomChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roomType, xpFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher._UnitVehiclesWatcher__onRentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher._UnitVehiclesWatcher__onVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher.validate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_getUnit", 
    "_goToHangar", 
    "_loadUnit", 
    "_showWindow", 
    "_unloadUnit", 
    "canKeepMode", 
    "fini", 
    "getConfirmDialogMeta", 
    "getPermissions", 
    "getPlayerInfo", 
    "getUnit", 
    "init", 
    "isPlayerJoined", 
    "leave", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._getUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._loadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._showWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._unloadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.g_currentVehicle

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.unit.entity.g_eventDispatcher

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

### gui.prb_control.entities.base.unit.entity.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.entity.lobbyHeaderNavigationPossibleCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.unit.entity.passCensor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor - **INHERITS** -> gui.prb_control.entities.base.requester.IUnitRequestProcessor (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.doRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.doRawRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitRequestProcessor._onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitRequestProcessor._sendRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.doRequestChain (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitRequestProcessor._sendNextRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.unitMgr_onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.unitMgr_onUnitResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.DynamicRosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.UnitRosterSettings (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.DynamicRosterSettings - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.DynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitRejoin (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity.UnitIntroEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntity (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getSlotsIterator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getExtra (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getReadyStates (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getPlayers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getUnitFullData (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getMembers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.validateLevels (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getShowLeadershipNotification (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getSlotState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getUnit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.doLeadershipNotificationShown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.initEvents (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.invalidateSelectedVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getCensoredComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getStats (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getCandidates (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getRosterType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.entity.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.base.unit.entity.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.entity.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.entities.base.unit.entity.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.entity.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.entities.base.unit.entity.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity - **IMPORTS** -> gui.prb_control.items.unit_items (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity.UnitIntroEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.unit.entity - **IMPORTS** -> gui.Scaleform.daapi.view.dialogs.rally_dialog_meta (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.setExtData (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.configure (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.isVisualOnly (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.canJoin (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.setKeepCurrentView (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.canCreate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitBrowserEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitBrowserEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitBrowserEntity.getBrowser (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitBrowserEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitCooldownManager - **INHERITS** -> gui.prb_control.entities.base.cooldown.PrbCooldownManager (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitCooldownManager - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitPermissions.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsValidator.validateStateToStartBattle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity - **IMPORTS** -> cgi (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.base.unit.entity.UnitEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.prb_control.entities.base.unit.entity.UnitActionsHandler - **INHERITS** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsHandler._canDoAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher._UnitVehiclesWatcher__onRentUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher._UnitVehiclesWatcher__onVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher._UnitVehiclesWatcher__onIgrRoomChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher.validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.JoinUnitModeCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.JoinUnitModeCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.JoinUnitModeCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitIntroPermissions - **INHERITS** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitIntroPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitIntroPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitIntroPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitIntroPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.NotSupportedActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.NotSupportedActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.NotSupportedActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity._showWindow (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity._unloadUnit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity._loadUnit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getUnit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity._getUnit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **INHERITS** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.setRostersSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.setVehicleList (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getReadyStates (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._reassign (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._doStopBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._removeClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getSlotState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.initEvents (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.isDynamic (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.doBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.changeOpened (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.kick (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitReadyMaskChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getCooldownTime (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.invite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getExtra (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getPlayers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._assign (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._clearVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.setReserve (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getStats (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.giveLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.changeComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._createRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._getRequestHandlers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._createVehicelsWatcher (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getCensoredComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.changeDivision (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.lock (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._getRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._switchActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getMembers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getShowLeadershipNotification (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.togglePlayerReadyAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.closeSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._doStartBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getCandidates (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getRosterType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._setReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.addListener (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._addClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._unassign (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.doAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.validateLevels (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.doLeadershipNotificationShown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._switchRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.getUnit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._getTimeLeftInIdle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._setVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity._resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx.getVehInvID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx.getVehTypeCD (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitIntroListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.IUnitIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitBrowserErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitAutoSearchStarted (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitAutoSearchSuccess (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitAutoSearchFinished (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **INHERITS** -> gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.invalidate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.resetCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.canSwitch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.canInvite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.isActive (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.setCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.getIntroType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.canDoActionWithoutVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.request (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.BasePrbEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.entity.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.base.unit.entity.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.entity.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.base.unit.entity.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.entity.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.base.unit.entity.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.BaseUnitEntity (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitEntity.getSlotsIterator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitEntity._buildFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitEntity.getUnitFullData (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitEntity.getRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitEntity.isParentControlActivated (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitEntity._buildStats (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitEntity._buildPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitEntity.invalidateSelectedVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitEntity.request (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **INHERITS** -> UnitBase.UnitBase (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getPlayerSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._setReadyMask (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._setEstimatedTimeInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getReadyMask (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getEstimatedTimeInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._closeSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getProfiles (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.unlock (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getMembers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._setVehicleList (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.isSlotFree (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.arePlayersReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._unpackVehicleDict (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.isSlotClosed (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._addPlayer (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getLegionarySlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._unpackPlayer (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._setProfileVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._setVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.removeAutoSearchFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getCreatorDBID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getMemberVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getPlayers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._openSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getCreator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.isOccupied (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.clearAutoSearchFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.destroy (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._setUnitFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getSelectedVehicleLevels (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getExtra (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.isEvent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getPlayerSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getFreeSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._clearVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getPrebattleType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.isPrebattlesSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.isRosterSet (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._giveLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._removePlayer (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.lock (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.unpackOps (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.updateUnitExtras (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.isPlayerReadyInSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._changePlayerRole (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.isSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.isSlotDisabled (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.setComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getRosterTypeID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getModalTimestamp (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getPlayer (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.setAutoSearchFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.setModalTimestamp (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ClientUnit._delProfileVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity - **IMPORTS** -> time (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection - **INHERITS** -> gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ListenersCollection.addListener (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ListenersCollection.suspend (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ListenersCollection.resume (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ListenersCollection.getListenersIterator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ListenersCollection.clear (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ListenersCollection.hasListener (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ListenersCollection._invokeListeners (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ListenersCollection._setListenerClass (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.ListenersCollection.removeListener (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx.isReady (Runtime class dictionary)