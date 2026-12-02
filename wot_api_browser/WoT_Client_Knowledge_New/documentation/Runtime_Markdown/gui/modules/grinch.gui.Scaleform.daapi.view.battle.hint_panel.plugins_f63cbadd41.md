# grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins
- **Objects:** 85
- **Updated:** 2026-12-02 11:00:15

## Objects

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/hint_panel/plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "CommandMapping", 
    "GrinchHelpPlugin", 
    "HintData", 
    "HintPriority", 
    "IBattleSessionProvider", 
    "R", 
    "SiegeIndicatorHintPlugin", 
    "absolute_import", 
    "backport", 
    "createPlugin", 
    "dependency", 
    "getReadableKey", 
    "getVirtualKey"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_GrinchHelpPlugin__sessionProvider", 
    "_canDisplayCustomHelpHint", 
    "_getHint", 
    "isSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin._canDisplayCustomHelpHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData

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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new HintData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new HintData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.centeredMessage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.hintCtx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.isKeyLong

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.key

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageRight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetX

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetY

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.priority

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.reducedPanning

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.vKey

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintPriority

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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider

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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.R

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

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_HINT_BATTLES_COOLDOWN", 
    "_HINT_DAY_COOLDOWN", 
    "_SiegeIndicatorHintPlugin__areOtherIndicatorsShown", 
    "_SiegeIndicatorHintPlugin__checkVehicleSuitability", 
    "_SiegeIndicatorHintPlugin__getSuitableSetting", 
    "_SiegeIndicatorHintPlugin__onHintTimeOut", 
    "_SiegeIndicatorHintPlugin__onHintUsed", 
    "_SiegeIndicatorHintPlugin__onPostMortemSwitched", 
    "_SiegeIndicatorHintPlugin__onRespawnBaseMoving", 
    "_SiegeIndicatorHintPlugin__onTryBustleFeedSwitch", 
    "_SiegeIndicatorHintPlugin__onTryRechargeableNitroActivate", 
    "_SiegeIndicatorHintPlugin__onTryRocketAccelerationActivate", 
    "_SiegeIndicatorHintPlugin__onTryStagedJetBoostersActivate", 
    "_SiegeIndicatorHintPlugin__onTryWheeledDashActivate", 
    "_SiegeIndicatorHintPlugin__onVehicleControlling", 
    "_SiegeIndicatorHintPlugin__onVehicleStateUpdated", 
    "_SiegeIndicatorHintPlugin__updateDestroyed", 
    "_SiegeIndicatorHintPlugin__updateHint", 
    "_getHint", 
    "isSuitable", 
    "sessionProvider", 
    "setPeriod", 
    "settingsCore", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__areOtherIndicatorsShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__checkVehicleSuitability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vTypeDesc, isPillboxVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__getSuitableSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryBustleFeedSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRechargeableNitroActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRocketAccelerationActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryStagedJetBoostersActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryWheeledDashActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.updateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.createPlugin

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.getReadableKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.getVirtualKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin.isSuitable (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin._getHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.GrinchHelpPlugin._canDisplayCustomHelpHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintPriority - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData._make (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageLeft (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData._asdict (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.key (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.hintCtx (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.isKeyLong (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.vKey (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetX (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.offsetY (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData._replace (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.priority (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.centeredMessage (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.reducedPanning (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintData.messageRight (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onRespawnBaseMoving (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.updateMapping (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryBustleFeedSwitch (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__getSuitableSetting (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__areOtherIndicatorsShown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.setPeriod (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateDestroyed (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._getHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRocketAccelerationActivate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleControlling (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryStagedJetBoostersActivate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__checkVehicleSuitability (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onPostMortemSwitched (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintTimeOut (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin.isSuitable (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRechargeableNitroActivate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryWheeledDashActivate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintUsed (Runtime class dictionary)