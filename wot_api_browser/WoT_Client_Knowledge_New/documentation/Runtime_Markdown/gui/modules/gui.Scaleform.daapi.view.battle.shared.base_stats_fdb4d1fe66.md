# gui.Scaleform.daapi.view.battle.shared.base_stats

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.base_stats
- **Objects:** 55
- **Updated:** 2026-12-02 11:00:43

## Objects

### gui.Scaleform.daapi.view.battle.shared.base_stats

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/base_stats.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "IBattleSessionProvider", 
    "InviteToPlatoonLogger", 
    "StatsBase", 
    "StatsBaseMeta", 
    "absolute_import", 
    "dependency", 
    "events"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_serializeShortAdditionalInfo", 
    "_sessionProvider", 
    "logPlatoonInvite"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger._serializeShortAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger.logPlatoonInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_StatsBase__handleHideCursor", 
    "_StatsBase__handleShowCursor", 
    "_dispose", 
    "_onToggleVisibility", 
    "_populate", 
    "acceptSquad", 
    "addToSquad", 
    "hasTabs", 
    "onToggleVisibility", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StatsBaseMeta.StatsBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._StatsBase__handleHideCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._StatsBase__handleShowCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._onToggleVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.acceptSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.addToSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.hasTabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.onToggleVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "acceptSquad", 
    "addToSquad", 
    "as_setIsInteractiveS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta.acceptSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta.addToSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta.as_setIsInteractiveS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger.logPlatoonInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger._serializeShortAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.base_stats - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase - **INHERITS** -> gui.Scaleform.daapi.view.meta.StatsBaseMeta.StatsBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.hasTabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.acceptSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._StatsBase__handleShowCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.onToggleVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._onToggleVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._StatsBase__handleHideCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.addToSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta.addToSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta.acceptSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta.as_setIsInteractiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)