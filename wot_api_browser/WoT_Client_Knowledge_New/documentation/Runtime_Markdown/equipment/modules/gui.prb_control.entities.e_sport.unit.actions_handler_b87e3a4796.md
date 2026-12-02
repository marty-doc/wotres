# gui.prb_control.entities.e_sport.unit.actions_handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.e_sport.unit.actions_handler
- **Objects:** 28
- **Updated:** 2026-12-02 11:15:20

## Objects

### gui.prb_control.entities.e_sport.unit.actions_handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/e_sport/unit/actions_handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AutoSearchUnitCtx", 
    "BattleQueueUnitCtx", 
    "DialogsInterface", 
    "ESportActionsHandler", 
    "FUNCTIONAL_FLAG", 
    "LOG_DEBUG", 
    "PREBATTLE_TYPE", 
    "SystemMessages", 
    "UnitActionsHandler", 
    "g_eventDispatcher", 
    "g_playerEvents", 
    "rally_dialog_meta", 
    "vehicleAmmoCheck"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AutoSearchUnitCtx__action", 
    "_AutoSearchUnitCtx__vehTypes", 
    "getAction", 
    "getActionName", 
    "getRequestType", 
    "getVehTypes", 
    "isRequestToStart"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx.getVehTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx.isRequestToStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleQueueUnitCtx__isActionStartBattle", 
    "getDemoArenaTypeID", 
    "getGamePlayMask", 
    "getRequestType", 
    "mmData", 
    "selectVehInvID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx.getDemoArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx.getGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ESportActionsHandler__onKickedFromQueue", 
    "clear", 
    "execute", 
    "executeInit", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler._ESportActionsHandler__onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler.executeInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.FUNCTIONAL_FLAG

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

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.prb_control.entities.e_sport.unit.actions_handler.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler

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

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler._canDoAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler.executeFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler.executeInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.g_eventDispatcher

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

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.g_playerEvents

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

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.actions_handler.vehicleAmmoCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

## Relationships

- gui.prb_control.entities.e_sport.unit.actions_handler - **IMPORTS** -> gui.Scaleform.daapi.view.dialogs.rally_dialog_meta (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.actions_handler - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.e_sport.unit.actions_handler.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx.getAction (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx.isRequestToStart (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx.getActionName (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.AutoSearchUnitCtx.getVehTypes (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler - **INHERITS** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler._canDoAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.UnitActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler - **INHERITS** -> gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler.showGUI (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler._ESportActionsHandler__onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler.clear (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.ESportActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx.getGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.actions_handler.BattleQueueUnitCtx.getDemoArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.actions_handler - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.prb_control.entities.e_sport.unit.actions_handler - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)