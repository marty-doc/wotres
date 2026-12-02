# fun_random.helpers.tips

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.helpers.tips
- **Objects:** 68
- **Updated:** 2026-12-02 10:59:54

## Objects

### fun_random.helpers.tips

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/helpers/tips.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FunRandomTipsCriteria", 
    "FunSubModesWatcher", 
    "IBattleSessionProvider", 
    "R", 
    "TipData", 
    "TipsCriteria", 
    "absolute_import", 
    "dependency", 
    "hasBattleSubMode", 
    "random"
  ]
}

### fun_random.helpers.tips.FunRandomTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FunRandomTipsCriteria__sessionProvider", 
    "_getTipsValidator", 
    "find"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.helpers.tips.FunRandomTipsCriteria._getTipsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunRandomTipsCriteria"
}

### fun_random.helpers.tips.FunRandomTipsCriteria.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunRandomTipsCriteria"
}

### fun_random.helpers.tips.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### fun_random.helpers.tips.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios

### fun_random.helpers.tips.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios

### fun_random.helpers.tips.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios

### fun_random.helpers.tips.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios

### fun_random.helpers.tips.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios

### fun_random.helpers.tips.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios

### fun_random.helpers.tips.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios

### fun_random.helpers.tips.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios

### fun_random.helpers.tips.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios

### fun_random.helpers.tips.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios

### fun_random.helpers.tips.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### fun_random.helpers.tips.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios

### fun_random.helpers.tips.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios

### fun_random.helpers.tips.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### fun_random.helpers.tips.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios

### fun_random.helpers.tips.IBattleSessionProvider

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

### fun_random.helpers.tips.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### fun_random.helpers.tips.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### fun_random.helpers.tips.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### fun_random.helpers.tips.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### fun_random.helpers.tips.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### fun_random.helpers.tips.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### fun_random.helpers.tips.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### fun_random.helpers.tips.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### fun_random.helpers.tips.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### fun_random.helpers.tips.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### fun_random.helpers.tips.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### fun_random.helpers.tips.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### fun_random.helpers.tips.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### fun_random.helpers.tips.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### fun_random.helpers.tips.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### fun_random.helpers.tips.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### fun_random.helpers.tips.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### fun_random.helpers.tips.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### fun_random.helpers.tips.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### fun_random.helpers.tips.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### fun_random.helpers.tips.TipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isValid"
  ], 
  "bases": [
    "helpers.tips._BattleLoadingTipData"
  ]
}

### fun_random.helpers.tips.TipData.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.TipData"
}

### fun_random.helpers.tips.TipsCriteria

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

### fun_random.helpers.tips.TipsCriteria._findRandomTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.TipsCriteria"
}

### fun_random.helpers.tips.TipsCriteria._getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.TipsCriteria"
}

**Additional Topics:** Battle Logic

### fun_random.helpers.tips.TipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.TipsCriteria"
}

### fun_random.helpers.tips.TipsCriteria._getTipsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.TipsCriteria"
}

### fun_random.helpers.tips.TipsCriteria._suitableTipPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.TipsCriteria"
}

### fun_random.helpers.tips.TipsCriteria.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.TipsCriteria"
}

### fun_random.helpers.tips.TipsCriteria.setContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.tips.TipsCriteria"
}

**Additional Topics:** Localization and Text

### fun_random.helpers.tips.hasBattleSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios

## Relationships

- fun_random.helpers.tips.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.helpers.tips.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.helpers.tips.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.helpers.tips - **IMPORTS** -> random (Runtime module namespace reference)
- fun_random.helpers.tips - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.helpers.tips.TipsCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> fun_random.helpers.tips.TipsCriteria._suitableTipPredicate (Runtime class dictionary)
- fun_random.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> fun_random.helpers.tips.TipsCriteria._getArenaGuiType (Runtime class dictionary)
- fun_random.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> fun_random.helpers.tips.TipsCriteria._getTipsValidator (Runtime class dictionary)
- fun_random.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> fun_random.helpers.tips.TipsCriteria._getTargetList (Runtime class dictionary)
- fun_random.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> fun_random.helpers.tips.TipsCriteria._findRandomTip (Runtime class dictionary)
- fun_random.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> fun_random.helpers.tips.TipsCriteria.setContext (Runtime class dictionary)
- fun_random.helpers.tips.TipsCriteria - **DECLARES_METHOD** -> fun_random.helpers.tips.TipsCriteria.find (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_PROPERTY** -> fun_random.helpers.tips.IBattleSessionProvider.dynamic (Runtime property descriptor)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_PROPERTY** -> fun_random.helpers.tips.IBattleSessionProvider.battleCache (Runtime property descriptor)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_PROPERTY** -> fun_random.helpers.tips.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.start (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.exit (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_PROPERTY** -> fun_random.helpers.tips.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.stop (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_PROPERTY** -> fun_random.helpers.tips.IBattleSessionProvider.shared (Runtime property descriptor)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_PROPERTY** -> fun_random.helpers.tips.IBattleSessionProvider.invitations (Runtime property descriptor)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.getCtx (Runtime class dictionary)
- fun_random.helpers.tips.IBattleSessionProvider - **DECLARES_METHOD** -> fun_random.helpers.tips.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- fun_random.helpers.tips.TipData - **INHERITS** -> helpers.tips._BattleLoadingTipData (Runtime class __bases__)
- fun_random.helpers.tips.TipData - **DECLARES_METHOD** -> fun_random.helpers.tips.TipData.isValid (Runtime class dictionary)
- fun_random.helpers.tips.FunRandomTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- fun_random.helpers.tips.FunRandomTipsCriteria - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.helpers.tips.FunRandomTipsCriteria - **DECLARES_METHOD** -> fun_random.helpers.tips.FunRandomTipsCriteria.find (Runtime class dictionary)
- fun_random.helpers.tips.FunRandomTipsCriteria - **DECLARES_METHOD** -> fun_random.helpers.tips.FunRandomTipsCriteria._getTipsValidator (Runtime class dictionary)