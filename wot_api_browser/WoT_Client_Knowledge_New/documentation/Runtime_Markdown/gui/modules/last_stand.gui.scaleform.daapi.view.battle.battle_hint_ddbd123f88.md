# last_stand.gui.scaleform.daapi.view.battle.battle_hint

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.battle_hint
- **Objects:** 88
- **Updated:** 2026-12-02 11:21:16

## Objects

### last_stand.gui.scaleform.daapi.view.battle.battle_hint

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/battle_hint.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleHint", 
    "BattleHintComponent", 
    "BattleHintMeta", 
    "BattleHintProgressConvoyMeta", 
    "BattleHintProgressDefenceMeta", 
    "BattleReplay", 
    "ConvoyProgressBarBattleHint", 
    "DefenceProgressBarBattleHint", 
    "IBattleSessionProvider", 
    "LS_BATTLE_HINTS_QUEUE_ID", 
    "ProgressBarMixin", 
    "absolute_import", 
    "copy", 
    "decimal_round", 
    "dependency", 
    "division", 
    "typing"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BATTLE_CTRL_ID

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

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_cancelFadeOut", 
    "_dispose", 
    "_hideHint", 
    "_onBattleGoalChanged", 
    "_populate", 
    "_showHint", 
    "guiSessionProvider", 
    "lsBattleGuiCtrl"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
    "last_stand.gui.scaleform.daapi.view.meta.BattleHintMeta.BattleHintMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._cancelFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._onBattleGoalChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goalName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleHintComponent__sessionProvider", 
    "_cancelFadeOut", 
    "_hideHint", 
    "_showHint", 
    "cancelFadeOut", 
    "getBattleHintsQueueParams", 
    "hideHint", 
    "onFadeOutFinished", 
    "showHint"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.component.IBattleHintView"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent._cancelFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent._hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent._showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.cancelFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.getBattleHintsQueueParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.onFadeOutFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.showHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_cancelFadeOutS", 
    "as_clearPinnableHintS", 
    "as_hideHintS", 
    "as_showHintS", 
    "onFadeOutFinished"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_cancelFadeOutS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_clearPinnableHintS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_hideHintS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_showHintS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.onFadeOutFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressConvoyMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setConvoyVehiclesStatusS"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressDefenceMeta.BattleHintProgressDefenceMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressConvoyMeta.as_setConvoyVehiclesStatusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressConvoyMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_handleAsReplayS", 
    "as_updateHealthPointsS", 
    "as_updateProgressS", 
    "as_updateVehiclesS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_handleAsReplayS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_updateHealthPointsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextWavePoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_updateProgressS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, progressValue, pointsLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_updateVehiclesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_dispose", 
    "_onConvoyDistanceIndicatorChanged", 
    "_onConvoyHealthChanged", 
    "_onConvoyStatusChanged", 
    "_onEnemiesStatusChanged", 
    "_populate"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin", 
    "last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressConvoyMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onConvoyDistanceIndicatorChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distanceIndicator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onConvoyHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onConvoyStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, convoyStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onEnemiesStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemiesStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_dispose", 
    "_hideHint", 
    "_normalizeProgressValue", 
    "_onEnemiesInfoChanged", 
    "_onEnemiesStatusChanged", 
    "_onHealthBreakpointsChanged", 
    "_populate", 
    "_updateProgressBar"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin", 
    "last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressDefenceMeta.BattleHintProgressDefenceMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._normalizeProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentValue, maxValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._onEnemiesInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemiesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._onEnemiesStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemiesStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._onHealthBreakpointsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, healthBreakpoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._updateProgressBar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemiesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider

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

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEAD_ENEMY_STATUS_POSTFIX", 
    "DEFAULT_ENEMY_STATUS", 
    "STATUS_SORTING_ORDER", 
    "_formatEnemiesStatus", 
    "_getEnemiesInfo"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin._formatEnemiesStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemiesStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin._getEnemiesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_showHintS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.onFadeOutFinished (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_cancelFadeOutS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_clearPinnableHintS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_hideHintS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint - **INHERITS** -> last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressDefenceMeta.BattleHintProgressDefenceMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._onEnemiesInfoChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._hideHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._onEnemiesStatusChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._updateProgressBar (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._normalizeProgressValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._onHealthBreakpointsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_handleAsReplayS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_updateVehiclesS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_updateProgressS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_updateHealthPointsS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressConvoyMeta - **INHERITS** -> last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressDefenceMeta.BattleHintProgressDefenceMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressConvoyMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressConvoyMeta.as_setConvoyVehiclesStatusS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin._formatEnemiesStatus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin._getEnemiesInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint - **INHERITS** -> last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressConvoyMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onConvoyHealthChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onEnemiesStatusChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onConvoyStatusChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onConvoyDistanceIndicatorChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint - **INHERITS** -> gui.battle_control.controllers.battle_hints.component.BattleHintComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint - **INHERITS** -> last_stand.gui.scaleform.daapi.view.meta.BattleHintMeta.BattleHintMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._showHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._hideHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._cancelFadeOut (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._onBattleGoalChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint - **IMPORTS** -> copy (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent - **INHERITS** -> gui.battle_control.controllers.battle_hints.component.IBattleHintView (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent._showHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent._hideHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.hideHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.showHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent._cancelFadeOut (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.onFadeOutFinished (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.getBattleHintsQueueParams (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.cancelFadeOut (Runtime class dictionary)