# gui.battle_control.controllers.battle_hints.replay

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.battle_hints.replay
- **Objects:** 24
- **Updated:** 2026-12-02 11:04:00

## Objects

### gui.battle_control.controllers.battle_hints.replay

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/battle_hints/replay.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BattleHintsReplayPlayer", 
    "BattleHintsReplayRecorder", 
    "BattleReplay", 
    "CallbackDataNames", 
    "Dict", 
    "IBattleHintsOverlapController", 
    "Optional", 
    "Union", 
    "_logger", 
    "absolute_import", 
    "battleHintsModelsMgr", 
    "dependency", 
    "g_playerEvents", 
    "getLogger", 
    "getReplayController", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getHint", 
    "_hideHint", 
    "_overlapController", 
    "_showHint", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hintName, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer._hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hintName, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer._showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hintName, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "onHideBattleHint", 
    "onShowBattleHint", 
    "serializeMethod"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Replays and Battle Recording, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder"
}

**Additional Topics:** Replays and Battle Recording, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder.onHideBattleHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder"
}

**Additional Topics:** Replays and Battle Recording, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder.onShowBattleHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder"
}

**Additional Topics:** Replays and Battle Recording, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder.serializeMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, hintName, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder"
}

**Additional Topics:** Replays and Battle Recording, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_hints.replay.CallbackDataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.battle_hints.replay.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.replay.Dict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "fini", 
    "hintHidden", 
    "hintShown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController.hintHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController.hintShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.battle_hints.replay._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.battle_hints.replay.g_playerEvents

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

### gui.battle_control.controllers.battle_hints.replay.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.battle_hints.replay.getReplayController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleHintsCtrl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

## Relationships

- gui.battle_control.controllers.battle_hints.replay - **IMPORTS** -> hints.battle.manager (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.replay - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.replay - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer.fini (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer._hideHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer._getHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayPlayer._showHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.replay.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.replay.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.replay.Dict - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.replay.Dict._gorg (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController.fini (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController.hintHidden (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.replay.IBattleHintsOverlapController.hintShown (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder.fini (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder.serializeMethod (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder.onHideBattleHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_hints.replay.BattleHintsReplayRecorder.onShowBattleHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.replay - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.replay - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.controllers.battle_hints.replay.CallbackDataNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.replay - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)