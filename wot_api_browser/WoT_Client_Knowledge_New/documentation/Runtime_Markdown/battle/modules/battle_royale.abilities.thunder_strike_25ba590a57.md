# battle_royale.abilities.thunder_strike

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.abilities.thunder_strike
- **Objects:** 70
- **Updated:** 2026-12-02 10:57:32

## Objects

### battle_royale.abilities.thunder_strike

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/abilities/thunder_strike.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "ComponentProperty", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "List", 
    "Math", 
    "ThunderStrike", 
    "ThunderStrikeLoader", 
    "ThunderStrikeSystem", 
    "ThunderStrikeVisualizer", 
    "absolute_import", 
    "dependency", 
    "registerComponent", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battle_royale.abilities.thunder_strike.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battle_royale.abilities.thunder_strike.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battle_royale.abilities.thunder_strike.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battle_royale.abilities.thunder_strike.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### battle_royale.abilities.thunder_strike.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battle_royale.abilities.thunder_strike.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battle_royale.abilities.thunder_strike.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.thunder_strike.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.thunder_strike.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.thunder_strike.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.thunder_strike.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.thunder_strike.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.thunder_strike.IBattleSessionProvider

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

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### battle_royale.abilities.thunder_strike.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_royale.abilities.thunder_strike.List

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

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.List"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.ThunderStrike

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "hitThunderStrike"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.ThunderStrike.hitThunderStrike

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrike"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ThunderStrikeLoader__guiSessionProvider", 
    "_ThunderStrikeLoader__isAttackerAlly", 
    "_ThunderStrikeLoader__launch", 
    "_ThunderStrikeLoader__onPrefabLoaded", 
    "_ThunderStrikeLoader__onUpdateObservedVehicleData", 
    "_ThunderStrikeLoader__processHit", 
    "_ThunderStrikeLoader__removePrefab", 
    "_ThunderStrikeLoader__showGuiMarker", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__isAttackerAlly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__launch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__onPrefabLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__onUpdateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__processHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__removePrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__showGuiMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Battle Interface and HUD

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battle_royale.abilities.thunder_strike.ThunderStrikeSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Reactions", 
    "ThunderLoaderActivated", 
    "ThunderLoaderDeactivated", 
    "ThunderStrikeActivated", 
    "update", 
    "visualizeThunderStrike"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.thunder_strike.ThunderStrikeSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.thunder_strike.ThunderStrikeSystem.visualizeThunderStrike

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __, go, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.thunder_strike.ThunderStrikeVisualizer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "strikePrefab"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.thunder_strike.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- battle_royale.abilities.thunder_strike - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battle_royale.abilities.thunder_strike.ThunderStrikeSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrikeSystem - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.ThunderStrikeSystem.visualizeThunderStrike (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeSystem - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.ThunderStrikeSystem.update (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrike - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrike - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrike - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.ThunderStrike.hitThunderStrike (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeVisualizer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.thunder_strike.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.thunder_strike.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.ComponentProperty - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.thunder_strike.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.thunder_strike.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.List - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.List._gorg (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.CallbackDelayer.delayCallback (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.CallbackDelayer.destroy (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.CallbackDelayer.stopCallback (Runtime class dictionary)
- battle_royale.abilities.thunder_strike - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.abilities.thunder_strike - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__onPrefabLoaded (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.ThunderStrikeLoader.activate (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__processHit (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__launch (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.ThunderStrikeLoader.deactivate (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__removePrefab (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__isAttackerAlly (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__onUpdateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__showGuiMarker (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.abilities.thunder_strike - **IMPORTS** -> CGF (Runtime module namespace reference)
- battle_royale.abilities.thunder_strike - **IMPORTS** -> Math (Runtime module namespace reference)