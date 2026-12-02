# grinch.gui.Scaleform.daapi.view.battle.grinch_hud

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.battle.grinch_hud
- **Objects:** 120
- **Updated:** 2026-12-02 11:00:15

## Objects

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/grinch_hud.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "BotNamingType", 
    "GrinchHud", 
    "GrinchHudComponent", 
    "GrinchHudView", 
    "IAbstractPeriodView", 
    "IArenaLoadCtrlListener", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "InjectComponentAdaptor", 
    "LocalizableBotName", 
    "R", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getMasterVehicleInfo", 
    "isMastersSlave", 
    "logging"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONFIG_TYPE", 
    "CREW_MEMBER", 
    "CUSTOM", 
    "DEFAULT", 
    "MASTER", 
    "VEHICLE_MODEL", 
    "_descriptions", 
    "_parseDict", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_makeInjectView", 
    "_sessionProvider", 
    "arenaLoadCompleted", 
    "setPeriod"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "GRINCH_HUD_R", 
    "gui", 
    "hud"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent.hud

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "_GrinchHudView__abilitiesPanelCtrl", 
    "_GrinchHudView__capturablePointsCtrl", 
    "_GrinchHudView__initDamageIndicatorModel", 
    "_GrinchHudView__initHomebaseMarkerModel", 
    "_GrinchHudView__initTeamScoreModel", 
    "_GrinchHudView__missileHudCtrl", 
    "_GrinchHudView__onTeamPresentsPointsUpdated", 
    "_GrinchHudView__onTeamScoreUpdated", 
    "_GrinchHudView__onVehiclePointsUpdated", 
    "_GrinchHudView__onVehicleStateUpdated", 
    "_GrinchHudView__playersPanelCtrl", 
    "_GrinchHudView__setArenaPeriodPanelState", 
    "_GrinchHudView__setup", 
    "_GrinchHudView__tankPanelCtrl", 
    "_GrinchHudView__teamGuiOrder", 
    "_GrinchHudView__teamSortKey", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_hasCapturableBases", 
    "_onArenaPeriodChange", 
    "_onHomebaseMarkerEvent", 
    "_onLoading", 
    "_onTurretDeployEvent", 
    "_onTurretStacksUpdatedEvent", 
    "_updateHint", 
    "addHitDirection", 
    "arenaLoadCompleted", 
    "haveMissileEquipment", 
    "hideHint", 
    "hideHitDirection", 
    "sessionProvider", 
    "showHint", 
    "updateMarkersCounter", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initDamageIndicatorModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initHomebaseMarkerModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initTeamScoreModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onTeamPresentsPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentsDelivered, presentsLost, presentsOnBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onTeamScoreUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, score)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onVehiclePointsUpdated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__setArenaPeriodPanelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__teamSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._hasCapturableBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaPeriod, _, __, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onHomebaseMarkerEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onTurretDeployEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onTurretStacksUpdatedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._updateHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, subtext, hasBanner, countdown, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, attackerMatrix, isPenetration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.haveMissileEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.hideHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, subtext, hasBanner, showCountdown, countdown, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.updateMarkersCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setAdditionalInfo", 
    "setCountdown", 
    "setPeriod", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.hideCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.hideTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "arenaLoadCompleted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider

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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._addInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._createInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._destroyInjected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._injectView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._removeInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.getInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.isFlashComponentRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.unregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CONFIGS", 
    "create", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (namingType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.R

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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud._logger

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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.getMasterVehicleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.isMastersSlave

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud - **INHERITS** -> gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud.setPeriod (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud._makeInjectView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud.arenaLoadCompleted (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType.parse (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.entitiesFactory (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.scale (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.resourceManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.uiLogger (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.formatters (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.fini (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.init (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.layoutManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.windowsManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.systemLocale (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.tutorial (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName.parse (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName.create (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **INHERITS** -> gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._injectView (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent.hud (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **INHERITS** -> gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._getListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onVehiclePointsUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__setup (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.viewModel (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.arenaLoadCompleted (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__teamSortKey (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._hasCapturableBases (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onHomebaseMarkerEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.updateMarkersCounter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initHomebaseMarkerModel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._finalize (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.showHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initTeamScoreModel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.haveMissileEquipment (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._getEvents (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onTeamPresentsPointsUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initDamageIndicatorModel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onTurretStacksUpdatedEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onArenaPeriodChange (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onLoading (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onTeamScoreUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.addHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.hideHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onTurretDeployEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._updateHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__setArenaPeriodPanelState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.hideHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener.arenaLoadCompleted (Runtime class dictionary)