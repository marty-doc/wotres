# last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel
- **Objects:** 49
- **Updated:** 2026-12-02 11:21:24

## Objects

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/souls_counter_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "IBattleSessionProvider", 
    "LSSoulsCounter", 
    "PointCounterMeta", 
    "absolute_import", 
    "dependency", 
    "isLowPreset", 
    "weakref"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider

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

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LSSoulsCounter__enableAnimation", 
    "_LSSoulsCounter__onSoulsChanged", 
    "_LSSoulsCounter__sessionProvider", 
    "_dispose", 
    "_onSoulsContainerReady", 
    "_populate"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._LSSoulsCounter__enableAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._LSSoulsCounter__onSoulsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newCount, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._onSoulsContainerReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleSoulsContainer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_enableAnimationS", 
    "as_setSoulsCapS", 
    "as_updateCountS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta.as_enableAnimationS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta.as_setSoulsCapS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta.as_updateCountS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count, reasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.isLowPreset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter - **INHERITS** -> last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._LSSoulsCounter__enableAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._onSoulsContainerReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._LSSoulsCounter__onSoulsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel - **IMPORTS** -> weakref (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta.as_enableAnimationS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta.as_setSoulsCapS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta.as_updateCountS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)