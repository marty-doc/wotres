# gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter
- **Objects:** 84
- **Updated:** 2026-12-02 11:06:08

## Objects

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/battle/prebattle_highlights/presenters/vehicle_markers_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "IBattleSessionProvider", 
    "MARKER_X_FACTOR", 
    "MARKER_Y_FACTOR", 
    "Math", 
    "PrebattleHighlightsMarkerModel", 
    "SubModelPresenter", 
    "VehicleMarkersSubPresenter", 
    "WGMarkerPositionController", 
    "absolute_import", 
    "avatar_getter", 
    "constants", 
    "dependency", 
    "fillPrestigeEmblemModel", 
    "isPremium", 
    "nations", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Social Features and Communication

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Controls and Input

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Security and Validation

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Replays and Battle Recording

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.MARKER_X_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.MARKER_Y_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getPersonal", 
    "getPosx", 
    "getPosy", 
    "getPrestigeEmblemType", 
    "getSquadIndex", 
    "getUserNameType", 
    "getVehId", 
    "getVehicleType", 
    "prestigeEmblem", 
    "setPersonal", 
    "setPosx", 
    "setPosy", 
    "setSquadIndex", 
    "setVehId", 
    "userName", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPersonal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPosx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPosy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPrestigeEmblemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getSquadIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getUserNameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getVehId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.prestigeEmblem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setPersonal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setPosx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setPosy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setSquadIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setVehId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_VehicleMarkersSubPresenter__initMarkers", 
    "_VehicleMarkersSubPresenter__sessionProvider", 
    "_VehicleMarkersSubPresenter__setPlayerInfo", 
    "_VehicleMarkersSubPresenter__setPrestigeInfo", 
    "_VehicleMarkersSubPresenter__setVehicleInfo", 
    "finalize", 
    "packModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__initMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPrestigeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter"
}

**Additional Topics:** Battle Interface and HUD, Vehicles, Battle Logic, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "add", 
    "clear", 
    "remove"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController.add

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

add(*args, **kwargs)
Overloaded function.

1. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: Vector3) -> None

2. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: Math.MatrixProvider) -> None

3. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: BW::ScaleformBW::WGVehicleMarkersMatrixProvider) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController"
}

**Additional Topics:** Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

clear(self: GUI.WGMarkerPositionController) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

remove(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.fillPrestigeEmblemModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, level, vehCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.isPremium

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Store and Purchases

## Relationships

- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPrestigeInfo (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPlayerInfo (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__initMarkers (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter.packModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setVehicleInfo (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getSquadIndex (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setPersonal (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPersonal (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.prestigeEmblem (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setSquadIndex (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getVehId (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.userName (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel._initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setPosy (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getUserNameType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPrestigeEmblemType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setPosx (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setVehId (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.vehicle (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPosy (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPosx (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getVehicleType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController.remove (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController.clear (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController.add (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter - **IMPORTS** -> constants (Runtime module namespace reference)