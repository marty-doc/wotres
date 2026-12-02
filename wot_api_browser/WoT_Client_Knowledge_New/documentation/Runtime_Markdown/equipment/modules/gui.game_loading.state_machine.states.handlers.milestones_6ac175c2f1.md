# gui.game_loading.state_machine.states.handlers.milestones

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.state_machine.states.handlers.milestones
- **Objects:** 20
- **Updated:** 2026-12-02 11:05:45

## Objects

### gui.game_loading.state_machine.states.handlers.milestones

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/state_machine/states/handlers/milestones.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "Event", 
    "IS_DEVELOPMENT", 
    "Milestones", 
    "MilestonesHandler", 
    "MilestonesTypes", 
    "ProgressBarMilestonesHandler", 
    "StatusTextMilestonesHandler", 
    "_logger", 
    "first", 
    "g_playerEvents", 
    "loggers", 
    "time", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.Milestones

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.Milestones._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.handlers.milestones.Milestones"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_chooseMilestonesType", 
    "_logTimeDelay", 
    "_milestone", 
    "_milestones", 
    "_milestonesSettings", 
    "_onLoadingMilestoneReached", 
    "_onStandardLoading", 
    "_time", 
    "chooseDefaultMilestoneType", 
    "getCurrentMilestone", 
    "onMilestoneReached", 
    "onMilestoneTypeChanged", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler._chooseMilestonesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, milestonesType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler._logTimeDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler._onLoadingMilestoneReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, milestoneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler._onStandardLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler.chooseDefaultMilestoneType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler.getCurrentMilestone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.MilestonesTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT", 
    "STANDARD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.MilestonesTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.handlers.milestones.MilestonesTypes"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.ProgressBarMilestonesHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.StatusTextMilestonesHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.game_loading.state_machine.states.handlers.milestones._logger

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

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.game_loading.state_machine.states.handlers.milestones.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.handlers.milestones.g_playerEvents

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

## Relationships

- gui.game_loading.state_machine.states.handlers.milestones - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.handlers.milestones.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.handlers.milestones.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.state_machine.states.handlers.milestones.Milestones - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.handlers.milestones.Milestones._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.states.handlers.milestones - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.state_machine.states.handlers.milestones - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.game_loading.state_machine.states.handlers.milestones - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.handlers.milestones.StatusTextMilestonesHandler - **INHERITS** -> gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler (Runtime class __bases__)
- gui.game_loading.state_machine.states.handlers.milestones.ProgressBarMilestonesHandler - **INHERITS** -> gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler (Runtime class __bases__)
- gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler._logTimeDelay (Runtime class dictionary)
- gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler.stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler._chooseMilestonesType (Runtime class dictionary)
- gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler.start (Runtime class dictionary)
- gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler.chooseDefaultMilestoneType (Runtime class dictionary)
- gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler._onStandardLoading (Runtime class dictionary)
- gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler.getCurrentMilestone (Runtime class dictionary)
- gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler._onLoadingMilestoneReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.handlers.milestones - **IMPORTS** -> time (Runtime module namespace reference)
- gui.game_loading.state_machine.states.handlers.milestones - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_loading.state_machine.states.handlers.milestones.MilestonesTypes - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.handlers.milestones.MilestonesTypes - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.state_machine.states.handlers.milestones.MilestonesTypes - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.handlers.milestones.MilestonesTypes._member_type_ (Runtime class dictionary)