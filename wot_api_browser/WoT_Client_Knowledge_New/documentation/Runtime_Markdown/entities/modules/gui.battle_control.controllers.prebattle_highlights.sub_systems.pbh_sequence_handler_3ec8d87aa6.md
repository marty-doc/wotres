# gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler
- **Objects:** 143
- **Updated:** 2026-12-02 11:04:10

## Objects

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BasePbhSubSystem", 
    "CGF", 
    "EMPTY_SEQUENCE_LAYER_VALUE", 
    "EVENT_BUS_SCOPE", 
    "EXCLUDED_LAYERS", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "OrderedDict", 
    "PREBATTLE_SEQUENCE_EVENT_NAMES", 
    "PbhSequenceHandler", 
    "PetSystemEvent", 
    "PetTrigger", 
    "PrebattleEvent", 
    "Sequence", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "getPbhPrefabGo", 
    "getSpaceID", 
    "iteritems", 
    "logging", 
    "sequenceSubscribe", 
    "timeUntilEndOfPeriod", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "isReady", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.startFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.stopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PREBATTLE_SEQUENCE_EVENT_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ON_ANIMATION", 
    "ON_FOCUS_CAMERA_0", 
    "ON_FOCUS_CAMERA_1", 
    "ON_FOCUS_CAMERA_2", 
    "ON_PBH_ENDS", 
    "ON_PET_HIGHLIGHT_ANIM", 
    "ON_START_PBH_STAGE"
  ], 
  "bases": []
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_PbhSequenceHandler__handleAnimationEvent", 
    "_PbhSequenceHandler__handlePbhEndsEvent", 
    "_PbhSequenceHandler__handlePbhPetHighlightAnim", 
    "_PbhSequenceHandler__handleStartPbhStageEvent", 
    "_PbhSequenceHandler__lobbyContext", 
    "_PbhSequenceHandler__notifyAnimationEnded", 
    "_PbhSequenceHandler__sessionProvider", 
    "clear", 
    "getSequenceData", 
    "getSequenceLayerInfo", 
    "isReady", 
    "prepareSequences", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handleAnimationEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Events and Handlers, Animation, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handlePbhEndsEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handlePbhPetHighlightAnim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handleStartPbhStageEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__notifyAnimationEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Events and Handlers, Animation, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.getSequenceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.getSequenceLayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.prepareSequences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.startFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.stopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PetSystemEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LAST_SEEN_SYNERGY_LEVEL_UPDATED", 
    "MEDAL_ANIMATION_SHOW", 
    "PET_OBJECT_PRESENTER_CLOSING", 
    "PET_OBJECT_PRESENTER_LOADING", 
    "PET_SEQUENCE", 
    "SEEN_IN_STORAGE_PET_IDS_UPDATED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PetTrigger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "FIRST_CLICK", 
    "FROM_EVENT_SCREEN", 
    "FROM_STORAGE", 
    "LOGIN", 
    "MEDAL", 
    "PBH_HIGHLIGHT", 
    "TO_EVENT_SCREEN", 
    "TO_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PrebattleEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ANIMATION_ENDED", 
    "ANIMATION_STARTED", 
    "NOT_SWITCHED", 
    "SWITCHED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "DEFAULT_LAYER_IDX", 
    "Paused", 
    "Running", 
    "State", 
    "Stopped", 
    "TRANSITION_LAYER_IDX", 
    "TRANSITION_LAYER_NAME", 
    "activeLayerIdx", 
    "activeLayerName", 
    "addPauseReaction", 
    "addStartReaction", 
    "addStopReaction", 
    "duration", 
    "getDurationByLayerName", 
    "layerNames", 
    "pause", 
    "removePauseReaction", 
    "removeStartReaction", 
    "removeStopReaction", 
    "requestLayerChange", 
    "requestLayerChangeByName", 
    "requestTime", 
    "speed", 
    "start", 
    "state", 
    "stop", 
    "syncSubSequences", 
    "time", 
    "transition"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.State

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  Stopped

  Paused

  Running

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.activeLayerIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.activeLayerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.addPauseReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.addStartReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.addStopReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.getDurationByLayerName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.layerNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.pause

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pause(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.removePauseReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.removeStartReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.removeStopReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.requestLayerChange

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.requestLayerChangeByName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.requestTime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestTime(self: GenericComponents.Sequence, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.speed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.start

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

start(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.syncSubSequences

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

syncSubSequences(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.time

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.transition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.getPbhPrefabGo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.getSpaceID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.sequenceSubscribe

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

sequenceSubscribe(arg0: int, arg1: unicode, arg2: Callable[[], None]) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.timeUntilEndOfPeriod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PrebattleEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **INHERITS** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handleStartPbhStageEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handlePbhPetHighlightAnim (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handlePbhEndsEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.prepareSequences (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handleAnimationEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.getSequenceLayerInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.getSequenceData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__notifyAnimationEnded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.activeLayerName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.syncSubSequences (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.addStopReaction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.layerNames (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.State (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.pause (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.requestLayerChangeByName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.duration (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.speed (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.requestTime (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.addPauseReaction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.removePauseReaction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.transition (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.state (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.addStartReaction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.removeStartReaction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.time (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.requestLayerChange (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.removeStopReaction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.activeLayerIdx (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.getDurationByLayerName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.keys (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.iteritems (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.update (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.pop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.move_to_end (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.popitem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.copy (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.iterkeys (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.fromkeys (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.setdefault (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.items (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.values (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.itervalues (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PetSystemEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PetTrigger - **INHERITS** -> __builtin__.object (Runtime class __bases__)