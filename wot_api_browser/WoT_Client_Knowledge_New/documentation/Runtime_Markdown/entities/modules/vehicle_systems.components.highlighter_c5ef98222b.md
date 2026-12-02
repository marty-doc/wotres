# vehicle_systems.components.highlighter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicle_systems.components.highlighter
- **Objects:** 72
- **Updated:** 2026-12-02 11:23:20

## Objects

### vehicle_systems.components.highlighter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/highlighter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "EdgeHighlightComponent", 
    "EdgeHighlightComponentArgs", 
    "Highlighter", 
    "HighlighterSystem", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "dependency", 
    "namedtuple", 
    "registerComponent", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.EdgeHighlightComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "colorIndex", 
    "drawMode", 
    "isFilled", 
    "playersTank"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.EdgeHighlightComponent.colorIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.EdgeHighlightComponent.drawMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.EdgeHighlightComponent.isFilled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.EdgeHighlightComponent.playersTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponent"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

EdgeHighlightComponentArgs(colorIndex, drawMode, filled, isPlayer)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "colorIndex", 
    "drawMode", 
    "filled", 
    "isPlayer"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new EdgeHighlightComponentArgs object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new EdgeHighlightComponentArgs object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.colorIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.drawMode

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.filled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.isPlayer

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "HIGHLIGHT_DISABLED", 
    "HIGHLIGHT_OFF", 
    "HIGHLIGHT_ON", 
    "HIGHLIGHT_SIMPLE", 
    "HIGHLIGHT_SUSPENDED", 
    "_Highlighter__doHighlightOperation", 
    "_Highlighter__getVehicle", 
    "_Highlighter__removeHighlightComponent", 
    "_Highlighter__updateHighlightComponent", 
    "activate", 
    "deactivate", 
    "destroy", 
    "domain", 
    "highlight", 
    "isDisabled", 
    "isOn", 
    "isSimpleEdge", 
    "removeHighlight", 
    "resumeHighlight", 
    "sessionProvider", 
    "setVehicle", 
    "setVehicleOwnership", 
    "status", 
    "suspendHighlight", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter._Highlighter__doHighlightOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, status, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### vehicle_systems.components.highlighter.Highlighter._Highlighter__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter._Highlighter__removeHighlightComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter._Highlighter__updateHighlightComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, status, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.Highlighter.highlight

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter.isOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter.isSimpleEdge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter.removeHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter.resumeHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter.setVehicleOwnership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.Highlighter.suspendHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.HighlighterSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Activate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.HighlighterSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.HighlighterSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### vehicle_systems.components.highlighter.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### vehicle_systems.components.highlighter.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### vehicle_systems.components.highlighter.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### vehicle_systems.components.highlighter.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.highlighter.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### vehicle_systems.components.highlighter.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### vehicle_systems.components.highlighter.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.highlighter.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.components.highlighter.EdgeHighlightComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- vehicle_systems.components.highlighter.EdgeHighlightComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.EdgeHighlightComponent.colorIndex (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.EdgeHighlightComponent.isFilled (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.EdgeHighlightComponent.drawMode (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.EdgeHighlightComponent.playersTank (Runtime property descriptor)
- vehicle_systems.components.highlighter.Highlighter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.Highlighter.status (Runtime property descriptor)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.Highlighter.activate (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.Highlighter.suspendHighlight (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.Highlighter.highlight (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.Highlighter._Highlighter__doHighlightOperation (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.Highlighter._Highlighter__updateHighlightComponent (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.Highlighter.isOn (Runtime property descriptor)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.Highlighter.setVehicle (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.Highlighter.isSimpleEdge (Runtime property descriptor)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.Highlighter.removeHighlight (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.Highlighter.deactivate (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.Highlighter.resumeHighlight (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.Highlighter.isDisabled (Runtime property descriptor)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.Highlighter._Highlighter__getVehicle (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.Highlighter.destroy (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.Highlighter.setVehicleOwnership (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.Highlighter._Highlighter__removeHighlightComponent (Runtime class dictionary)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.colorIndex (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._make (Runtime class dictionary)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._replace (Runtime class dictionary)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._asdict (Runtime class dictionary)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.isPlayer (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.drawMode (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.filled (Runtime property descriptor)
- vehicle_systems.components.highlighter - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.components.highlighter - **IMPORTS** -> weakref (Runtime module namespace reference)
- vehicle_systems.components.highlighter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- vehicle_systems.components.highlighter.HighlighterSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.highlighter.HighlighterSystem - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.HighlighterSystem.update (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.start (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.components.highlighter.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.highlighter.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicle_systems.components.highlighter - **IMPORTS** -> BigWorld (Runtime module namespace reference)