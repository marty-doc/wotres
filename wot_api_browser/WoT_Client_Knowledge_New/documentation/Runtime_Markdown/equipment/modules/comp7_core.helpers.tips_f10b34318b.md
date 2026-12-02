# comp7_core.helpers.tips

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_core.helpers.tips
- **Objects:** 53
- **Updated:** 2026-12-02 10:58:34

## Objects

### comp7_core.helpers.tips

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/helpers/tips.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Comp7BaseTipsCriteria", 
    "IBattleSessionProvider", 
    "SubMode", 
    "TipsCriteria", 
    "_COMP7_NIGHT_MAPS_TIPS_PATTERN", 
    "_comp7NightMapsTips", 
    "absolute_import", 
    "dependency", 
    "readTips", 
    "typing"
  ]
}

### comp7_core.helpers.tips.Comp7BaseTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getRegularTips", 
    "_getSubModeTips", 
    "_getTargetList", 
    "_sessionProvider"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### comp7_core.helpers.tips.Comp7BaseTipsCriteria._getRegularTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.Comp7BaseTipsCriteria"
}

### comp7_core.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.Comp7BaseTipsCriteria"
}

**Additional Topics:** Battle Modes and Scenarios

### comp7_core.helpers.tips.Comp7BaseTipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.Comp7BaseTipsCriteria"
}

### comp7_core.helpers.tips.IBattleSessionProvider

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

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### comp7_core.helpers.tips.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### comp7_core.helpers.tips.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_core.helpers.tips.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### comp7_core.helpers.tips.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### comp7_core.helpers.tips.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### comp7_core.helpers.tips.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### comp7_core.helpers.tips.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### comp7_core.helpers.tips.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### comp7_core.helpers.tips.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### comp7_core.helpers.tips.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### comp7_core.helpers.tips.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### comp7_core.helpers.tips.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### comp7_core.helpers.tips.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### comp7_core.helpers.tips.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### comp7_core.helpers.tips.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### comp7_core.helpers.tips.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### comp7_core.helpers.tips.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### comp7_core.helpers.tips.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### comp7_core.helpers.tips.SubMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "NIGHT_MAPS", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### comp7_core.helpers.tips.SubMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.SubMode"
}

**Additional Topics:** Battle Modes and Scenarios

### comp7_core.helpers.tips.TipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ctx", 
    "_findRandomTip", 
    "_getArenaGuiType", 
    "_getTargetList", 
    "_getTipsValidator", 
    "_suitableTipPredicate", 
    "_tipsValidator", 
    "find", 
    "setContext"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.helpers.tips.TipsCriteria._findRandomTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

### comp7_core.helpers.tips.TipsCriteria._getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

**Additional Topics:** Battle Logic

### comp7_core.helpers.tips.TipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

### comp7_core.helpers.tips.TipsCriteria._getTipsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

### comp7_core.helpers.tips.TipsCriteria._suitableTipPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

### comp7_core.helpers.tips.TipsCriteria.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

### comp7_core.helpers.tips.TipsCriteria.setContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

**Additional Topics:** Localization and Text

### comp7_core.helpers.tips._COMP7_NIGHT_MAPS_TIPS_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

^(comp7NightMaps\d+$)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### comp7_core.helpers.tips.readTips

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pattern)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7_core.helpers.tips - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_core.helpers.tips.TipsCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> comp7_core.helpers.tips.TipsCriteria._suitableTipPredicate (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> comp7_core.helpers.tips.TipsCriteria._getArenaGuiType (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> comp7_core.helpers.tips.TipsCriteria._getTipsValidator (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> comp7_core.helpers.tips.TipsCriteria._getTargetList (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> comp7_core.helpers.tips.TipsCriteria._findRandomTip (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> comp7_core.helpers.tips.TipsCriteria.setContext (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> comp7_core.helpers.tips.TipsCriteria.find (Runtime class dictionary)
- comp7_core.helpers.tips - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_core.helpers.tips.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.helpers.tips.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.helpers.tips.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.helpers.tips.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.start (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.helpers.tips.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.helpers.tips.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.helpers.tips.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.helpers.tips.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7_core.helpers.tips.SubMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_core.helpers.tips.SubMode - **DECLARES_METHOD** -> comp7_core.helpers.tips.SubMode._member_type_ (Runtime class dictionary)
- comp7_core.helpers.tips.Comp7BaseTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- comp7_core.helpers.tips.Comp7BaseTipsCriteria - **DECLARES_METHOD** -> comp7_core.helpers.tips.Comp7BaseTipsCriteria._getRegularTips (Runtime class dictionary)
- comp7_core.helpers.tips.Comp7BaseTipsCriteria - **DECLARES_METHOD** -> comp7_core.helpers.tips.Comp7BaseTipsCriteria._getTargetList (Runtime class dictionary)
- comp7_core.helpers.tips.Comp7BaseTipsCriteria - **DECLARES_METHOD** -> comp7_core.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips (Runtime class dictionary)