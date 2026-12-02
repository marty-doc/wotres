# PoiComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/PoiComponent
- **Objects:** 76
- **Updated:** 2026-12-02 10:57:01

## Objects

### PoiComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/PoiComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "CGF", 
    "DynamicScriptComponent", 
    "GenericComponents", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "List", 
    "Math", 
    "PoiComponent", 
    "PoiStateComponent", 
    "PoiStatus", 
    "PoiType", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "fixed_dict", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### PoiComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### PoiComponent.IBattleDynamicObjectsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### PoiComponent.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### PoiComponent.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### PoiComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### PoiComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### PoiComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### PoiComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### PoiComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### PoiComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### PoiComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### PoiComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### PoiComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### PoiComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### PoiComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### PoiComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### PoiComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### PoiComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### PoiComponent.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.List"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_PoiComponent__createVisual", 
    "_PoiComponent__getStatus", 
    "_PoiComponent__onPrefabLoaded", 
    "_PoiComponent__removeVisual", 
    "_PoiComponent__updateRadius", 
    "_onAvatarReady", 
    "_poiVisualConfig", 
    "onDestroy", 
    "set_invader", 
    "set_progress", 
    "set_status"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiComponent._PoiComponent__createVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.PoiComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiComponent._PoiComponent__getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.PoiComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiComponent._PoiComponent__onPrefabLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.PoiComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiComponent._PoiComponent__removeVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.PoiComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiComponent._PoiComponent__updateRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, root, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.PoiComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.PoiComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiComponent._poiVisualConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.PoiComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### PoiComponent.PoiComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.PoiComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### PoiComponent.PoiComponent.set_invader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.PoiComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiComponent.set_progress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.PoiComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiComponent.set_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.PoiComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_invader", 
    "_progress", 
    "_status", 
    "_updatedFields", 
    "id", 
    "invader", 
    "progress", 
    "resetUpdatedFields", 
    "status", 
    "type", 
    "updatedFields"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiStateComponent.invader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "PoiComponent.PoiStateComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiStateComponent.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "PoiComponent.PoiStateComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiStateComponent.resetUpdatedFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.PoiStateComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiStateComponent.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "PoiComponent.PoiStateComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiStateComponent.updatedFields

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.PoiStateComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE", 
    "CAPTURING", 
    "COOLDOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.PoiStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### PoiComponent.PoiType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ARTILLERY", 
    "ILLUMINATION_FLARE", 
    "RECON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiComponent.PoiType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiComponent.PoiType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### PoiComponent._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- PoiComponent.PoiStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- PoiComponent.PoiStatus - **DECLARES_METHOD** -> PoiComponent.PoiStatus._member_type_ (Runtime class dictionary)
- PoiComponent - **IMPORTS** -> helpers.fixed_dict (Runtime module namespace reference)
- PoiComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- PoiComponent.PoiStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PoiComponent.PoiStateComponent - **DECLARES_PROPERTY** -> PoiComponent.PoiStateComponent.status (Runtime property descriptor)
- PoiComponent.PoiStateComponent - **DECLARES_PROPERTY** -> PoiComponent.PoiStateComponent.invader (Runtime property descriptor)
- PoiComponent.PoiStateComponent - **DECLARES_METHOD** -> PoiComponent.PoiStateComponent.resetUpdatedFields (Runtime class dictionary)
- PoiComponent.PoiStateComponent - **DECLARES_PROPERTY** -> PoiComponent.PoiStateComponent.updatedFields (Runtime property descriptor)
- PoiComponent.PoiStateComponent - **DECLARES_PROPERTY** -> PoiComponent.PoiStateComponent.progress (Runtime property descriptor)
- PoiComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- PoiComponent.DynamicScriptComponent - **DECLARES_METHOD** -> PoiComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- PoiComponent.DynamicScriptComponent - **DECLARES_METHOD** -> PoiComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- PoiComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> PoiComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- PoiComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> PoiComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- PoiComponent.DynamicScriptComponent - **DECLARES_METHOD** -> PoiComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- PoiComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> PoiComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- PoiComponent.DynamicScriptComponent - **DECLARES_METHOD** -> PoiComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- PoiComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> PoiComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- PoiComponent.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- PoiComponent.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- PoiComponent.List - **DECLARES_METHOD** -> PoiComponent.List._gorg (Runtime class dictionary)
- PoiComponent - **IMPORTS** -> CGF (Runtime module namespace reference)
- PoiComponent - **IMPORTS** -> weakref (Runtime module namespace reference)
- PoiComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- PoiComponent.PoiType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- PoiComponent.PoiType - **DECLARES_METHOD** -> PoiComponent.PoiType._member_type_ (Runtime class dictionary)
- PoiComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- PoiComponent.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PoiComponent.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> PoiComponent.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- PoiComponent.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> PoiComponent.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- PoiComponent.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> PoiComponent.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- PoiComponent.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> PoiComponent.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- PoiComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- PoiComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> PoiComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> PoiComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> PoiComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.start (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> PoiComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> PoiComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> PoiComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider - **DECLARES_METHOD** -> PoiComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- PoiComponent - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- PoiComponent - **IMPORTS** -> Math (Runtime module namespace reference)
- PoiComponent.PoiComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- PoiComponent.PoiComponent - **DECLARES_METHOD** -> PoiComponent.PoiComponent._onAvatarReady (Runtime class dictionary)
- PoiComponent.PoiComponent - **DECLARES_METHOD** -> PoiComponent.PoiComponent.set_progress (Runtime class dictionary)
- PoiComponent.PoiComponent - **DECLARES_METHOD** -> PoiComponent.PoiComponent.set_invader (Runtime class dictionary)
- PoiComponent.PoiComponent - **DECLARES_METHOD** -> PoiComponent.PoiComponent._PoiComponent__updateRadius (Runtime class dictionary)
- PoiComponent.PoiComponent - **DECLARES_METHOD** -> PoiComponent.PoiComponent._PoiComponent__createVisual (Runtime class dictionary)
- PoiComponent.PoiComponent - **DECLARES_METHOD** -> PoiComponent.PoiComponent._PoiComponent__onPrefabLoaded (Runtime class dictionary)
- PoiComponent.PoiComponent - **DECLARES_METHOD** -> PoiComponent.PoiComponent.onDestroy (Runtime class dictionary)
- PoiComponent.PoiComponent - **DECLARES_METHOD** -> PoiComponent.PoiComponent._PoiComponent__removeVisual (Runtime class dictionary)
- PoiComponent.PoiComponent - **DECLARES_METHOD** -> PoiComponent.PoiComponent._PoiComponent__getStatus (Runtime class dictionary)
- PoiComponent.PoiComponent - **DECLARES_METHOD** -> PoiComponent.PoiComponent.set_status (Runtime class dictionary)
- PoiComponent.PoiComponent - **DECLARES_PROPERTY** -> PoiComponent.PoiComponent._poiVisualConfig (Runtime property descriptor)