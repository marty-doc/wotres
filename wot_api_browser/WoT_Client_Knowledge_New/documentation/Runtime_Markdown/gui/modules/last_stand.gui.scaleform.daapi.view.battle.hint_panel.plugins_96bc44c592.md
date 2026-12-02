# last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins
- **Objects:** 85
- **Updated:** 2026-12-02 11:21:18

## Objects

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/hint_panel/plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "CommandMapping", 
    "HintData", 
    "HintPriority", 
    "IBattleSessionProvider", 
    "LSHelpPlugin", 
    "PreBattleHintPlugin", 
    "R", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getReadableKey", 
    "getVirtualKey", 
    "updatePlugins"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

HintData(vKey, key, isKeyLong, messageLeft, messageRight, offsetX, offsetY, priority, reducedPanning, hintCtx, centeredMessage)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "centeredMessage", 
    "hintCtx", 
    "isKeyLong", 
    "key", 
    "messageLeft", 
    "messageRight", 
    "offsetX", 
    "offsetY", 
    "priority", 
    "reducedPanning", 
    "vKey"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new HintData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new HintData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.centeredMessage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.hintCtx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.isKeyLong

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.key

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageRight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetX

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetY

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.priority

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.reducedPanning

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.vKey

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintPriority

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_COMMUNICATION", 
    "DEV_MAPS", 
    "DYN_SQUAD", 
    "HELP", 
    "MAPBOX", 
    "PILLBOX", 
    "QUESTS", 
    "RADAR", 
    "RESERVES", 
    "SIEGE", 
    "TRAJECTORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider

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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LSHelpPlugin__sessionProvider", 
    "_canDisplayCustomHelpHint", 
    "_getHint", 
    "isSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin._canDisplayCustomHelpHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_PreBattleHintPlugin__battleComHintSettings", 
    "_PreBattleHintPlugin__callbackDelayer", 
    "_PreBattleHintPlugin__canDisplayBattleCommunicationHint", 
    "_PreBattleHintPlugin__canDisplayPersonalReservesActivationHint", 
    "_PreBattleHintPlugin__canDisplayQuestHint", 
    "_PreBattleHintPlugin__canDisplayVehicleHelpHint", 
    "_PreBattleHintPlugin__displayHint", 
    "_PreBattleHintPlugin__handleLoadView", 
    "_PreBattleHintPlugin__handlePressQuestBtn", 
    "_PreBattleHintPlugin__handleShowBtnHint", 
    "_PreBattleHintPlugin__hasVehicleHelpHint", 
    "_PreBattleHintPlugin__haveReqLevel", 
    "_PreBattleHintPlugin__helpHintSettings", 
    "_PreBattleHintPlugin__hintInQueue", 
    "_PreBattleHintPlugin__isActive", 
    "_PreBattleHintPlugin__isInDisplayPeriod", 
    "_PreBattleHintPlugin__onHintTimeCooldown", 
    "_PreBattleHintPlugin__onHintTimeOut", 
    "_PreBattleHintPlugin__onVehicleControlling", 
    "_PreBattleHintPlugin__questHintSettings", 
    "_PreBattleHintPlugin__reservesHintSettings", 
    "_PreBattleHintPlugin__updateHintCounterOnStart", 
    "_PreBattleHintPlugin__vehicleId", 
    "_canDisplayCustomHelpHint", 
    "_getHint", 
    "_makeHintData", 
    "isActive", 
    "isSuitable", 
    "lobbyContext", 
    "sessionProvider", 
    "setPeriod", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayBattleCommunicationHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayPersonalReservesActivationHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayQuestHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayVehicleHelpHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vTypeDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__displayHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hintType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleLoadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handlePressQuestBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleShowBtnHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__hasVehicleHelpHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vTypeDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__updateHintCounterOnStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, vehicle, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._canDisplayCustomHelpHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._makeHintData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.updateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.R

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

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.getReadableKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.getVirtualKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.updatePlugins

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (plugins)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin.isSuitable (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin._getHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.LSHelpPlugin._canDisplayCustomHelpHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintPriority - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeCooldown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayPersonalReservesActivationHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.updateMapping (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__updateHintCounterOnStart (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._canDisplayCustomHelpHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeOut (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handlePressQuestBtn (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._getHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleLoadView (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayQuestHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__displayHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.setPeriod (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isSuitable (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayVehicleHelpHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayBattleCommunicationHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__hasVehicleHelpHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleShowBtnHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._makeHintData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData._make (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageLeft (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData._asdict (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.key (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.hintCtx (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.isKeyLong (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.vKey (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetX (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetY (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData._replace (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.priority (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.centeredMessage (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.reducedPanning (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageRight (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.hint_panel.plugins - **IMPORTS** -> CommandMapping (Runtime module namespace reference)