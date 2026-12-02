# gui.Scaleform.daapi.view.battle.shared.situation_indicators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.situation_indicators
- **Objects:** 71
- **Updated:** 2026-12-02 11:00:52

## Objects

### gui.Scaleform.daapi.view.battle.shared.situation_indicators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/situation_indicators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "CONST_CONTAINER", 
    "IBattleSessionProvider", 
    "PerkState", 
    "PerksSounds", 
    "R", 
    "SituationIndicators", 
    "SituationIndicatorsMeta", 
    "VEHICLE_VIEW_STATE", 
    "VEHICLE_VIEW_STATE_ID_TO_WEATHER_ZONE_NAME", 
    "WWISE", 
    "WeatherState", 
    "_getTooltip", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_replayEvents", 
    "makeTooltip", 
    "tankmen", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.PerkState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.PerksSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "PERK", 
    "PERK_STOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.R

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

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_SituationIndicators__onVehicleControlling", 
    "_SituationIndicators__onVehicleStateUpdated", 
    "_destroy", 
    "_dispose", 
    "_getLifeTime", 
    "_onReplayPaused", 
    "_populate", 
    "clearHUD", 
    "sessionProvider", 
    "setPerks", 
    "updatePerks"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SituationIndicatorsMeta.SituationIndicatorsMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._SituationIndicators__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._SituationIndicators__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._getLifeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, perkData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._onReplayPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPaused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators.clearHUD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators.setPerks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, perks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators.updatePerks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changedPerks, prevPerks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_clearPanelS", 
    "as_replayPauseS", 
    "as_setPerksS", 
    "as_setWeatherS", 
    "as_updatePerkS", 
    "as_updateWeatherS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_clearPanelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_replayPauseS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPaused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_setPerksS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_setWeatherS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_updatePerkS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, perkName, state, duration, lifeTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_updateWeatherS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, weatherName, state, toolTip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.WeatherState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators._getTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (weatherName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.g_replayEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.situation_indicators.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators - **INHERITS** -> gui.Scaleform.daapi.view.meta.SituationIndicatorsMeta.SituationIndicatorsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._getLifeTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators.updatePerks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._onReplayPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators.clearHUD (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._SituationIndicators__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators.setPerks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._SituationIndicators__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.PerksSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_setWeatherS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_replayPauseS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_updatePerkS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_updateWeatherS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_clearPanelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_setPerksS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.PerkState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.WeatherState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators - **IMPORTS** -> BigWorld (Runtime module namespace reference)