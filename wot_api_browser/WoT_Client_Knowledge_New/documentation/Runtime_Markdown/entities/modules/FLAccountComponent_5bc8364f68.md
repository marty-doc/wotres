# FLAccountComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/FLAccountComponent
- **Objects:** 23
- **Updated:** 2026-12-02 10:56:50

## Objects

### FLAccountComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/FLAccountComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "BaseAccountExtensionComponent", 
    "FLAccountComponent", 
    "LOG_DEBUG_DEV", 
    "QUEUE_TYPE", 
    "absolute_import", 
    "events", 
    "frontline_account_commands", 
    "skipResponse"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAccountComponent.BaseAccountExtensionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "account", 
    "base", 
    "instance"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### FLAccountComponent.BaseAccountExtensionComponent.account

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### FLAccountComponent.BaseAccountExtensionComponent.base

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### FLAccountComponent.BaseAccountExtensionComponent.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### FLAccountComponent.FLAccountComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "addFamePoints", 
    "createDevEpicPrebattle", 
    "createEpicTrainingPrebattle", 
    "dequeueEpic", 
    "enqueueEpic", 
    "flGameModeSetup", 
    "forceEpicDevStart", 
    "increaseAbility", 
    "resetEpicMetaGame", 
    "resetScreenShown", 
    "setSelectedAbilities", 
    "showFrontlineSysMessage", 
    "unlockFrontlineReserves"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAccountComponent.FLAccountComponent.addFamePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, famePoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAccountComponent.FLAccountComponent.createDevEpicPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, roundLength, isOpened, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAccountComponent.FLAccountComponent.createEpicTrainingPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, roundLength, isOpened, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### FLAccountComponent.FLAccountComponent.dequeueEpic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### FLAccountComponent.FLAccountComponent.enqueueEpic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### FLAccountComponent.FLAccountComponent.flGameModeSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### FLAccountComponent.FLAccountComponent.forceEpicDevStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAccountComponent.FLAccountComponent.increaseAbility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAccountComponent.FLAccountComponent.resetEpicMetaGame

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAccountComponent.FLAccountComponent.resetScreenShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, screenName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### FLAccountComponent.FLAccountComponent.setSelectedAbilities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listOfAbilities, vehicleCD, callback, isForVehsClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAccountComponent.FLAccountComponent.showFrontlineSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAccountComponent.FLAccountComponent.unlockFrontlineReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAccountComponent.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### FLAccountComponent.QUEUE_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### FLAccountComponent.events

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### FLAccountComponent.skipResponse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resultID, errorCode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- FLAccountComponent.FLAccountComponent - **INHERITS** -> BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- FLAccountComponent.FLAccountComponent - **DECLARES_METHOD** -> FLAccountComponent.FLAccountComponent.forceEpicDevStart (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent - **DECLARES_METHOD** -> FLAccountComponent.FLAccountComponent.createEpicTrainingPrebattle (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent - **DECLARES_METHOD** -> FLAccountComponent.FLAccountComponent.increaseAbility (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent - **DECLARES_METHOD** -> FLAccountComponent.FLAccountComponent.showFrontlineSysMessage (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent - **DECLARES_METHOD** -> FLAccountComponent.FLAccountComponent.resetEpicMetaGame (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent - **DECLARES_METHOD** -> FLAccountComponent.FLAccountComponent.unlockFrontlineReserves (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent - **DECLARES_METHOD** -> FLAccountComponent.FLAccountComponent.setSelectedAbilities (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent - **DECLARES_METHOD** -> FLAccountComponent.FLAccountComponent.addFamePoints (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent - **DECLARES_METHOD** -> FLAccountComponent.FLAccountComponent.dequeueEpic (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent - **DECLARES_METHOD** -> FLAccountComponent.FLAccountComponent.resetScreenShown (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent - **DECLARES_METHOD** -> FLAccountComponent.FLAccountComponent.enqueueEpic (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent - **DECLARES_METHOD** -> FLAccountComponent.FLAccountComponent.flGameModeSetup (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent - **DECLARES_METHOD** -> FLAccountComponent.FLAccountComponent.createDevEpicPrebattle (Runtime class dictionary)
- FLAccountComponent - **IMPORTS** -> frontline_common.frontline_account_commands (Runtime module namespace reference)
- FLAccountComponent - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- FLAccountComponent.BaseAccountExtensionComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- FLAccountComponent.BaseAccountExtensionComponent - **DECLARES_METHOD** -> FLAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- FLAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> FLAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- FLAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> FLAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- FLAccountComponent - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)