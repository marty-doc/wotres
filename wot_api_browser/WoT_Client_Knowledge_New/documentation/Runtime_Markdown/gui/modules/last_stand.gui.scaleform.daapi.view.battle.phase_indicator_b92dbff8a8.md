# last_stand.gui.scaleform.daapi.view.battle.phase_indicator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.phase_indicator
- **Objects:** 67
- **Updated:** 2026-12-02 11:21:22

## Objects

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/phase_indicator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "IBattleSessionProvider", 
    "LSArenaPhasesComponent", 
    "LSPhaseIndicator", 
    "Optional", 
    "PhaseIndicatorMeta", 
    "R", 
    "_PHASE", 
    "_R_INDICATOR", 
    "_WAVE", 
    "absolute_import", 
    "backport", 
    "dependency"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider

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

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent._onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent._setupEnvironment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.cleanBCMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.hideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.isLastPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.onCleanBCMarkersRequested

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.onHideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.set_activeEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.set_activePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.set_timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_LSPhaseIndicator__updateProgressInfo", 
    "_dispose", 
    "_populate", 
    "_update", 
    "sessionProvider"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.PhaseIndicatorMeta.PhaseIndicatorMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator._LSPhaseIndicator__updateProgressInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activePhase, phasesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaPhases)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.PhaseIndicatorMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setDataS", 
    "as_setVisibleS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.PhaseIndicatorMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.PhaseIndicatorMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.PhaseIndicatorMeta.as_setVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.phase_indicator.PhaseIndicatorMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator.R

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

**Additional Topics:** XML and Game Configuration

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator._PHASE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

phase

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator._R_INDICATOR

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

**Additional Topics:** XML and Game Configuration

### last_stand.gui.scaleform.daapi.view.battle.phase_indicator._WAVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wave

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator - **INHERITS** -> last_stand.gui.scaleform.daapi.view.meta.PhaseIndicatorMeta.PhaseIndicatorMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator._update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator._LSPhaseIndicator__updateProgressInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSPhaseIndicator._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.PhaseIndicatorMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.PhaseIndicatorMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.PhaseIndicatorMeta.as_setVisibleS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.PhaseIndicatorMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.PhaseIndicatorMeta.as_setDataS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.onPhaseTimeChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.onCleanBCMarkersRequested (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.onHideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.onPhaseChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.phase_indicator.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)