# gui.Scaleform.daapi.view.battle.shared.hint_panel.component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.hint_panel.component
- **Objects:** 71
- **Updated:** 2026-12-02 11:00:46

## Objects

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BattleHintPanel", 
    "BattleHintPanelMeta", 
    "BigWorld", 
    "CommandMapping", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "GameplayStateID", 
    "HintPluginsCollection", 
    "IAbstractPeriodView", 
    "IGameplayLogic", 
    "PluginsCollection", 
    "SoundGroups", 
    "absolute_import", 
    "dependency", 
    "first", 
    "partial", 
    "plugins", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.ARENA_PERIOD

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_BattleHintPanel__gameplayLogic", 
    "_BattleHintPanel__getActiveHintData", 
    "_BattleHintPanel__invalidateBtnHint", 
    "_BattleHintPanel__makeHotKey", 
    "_BattleHintPanel__prepareAndShowHint", 
    "_createPlugins", 
    "_dispose", 
    "_finiPlugins", 
    "_initPlugins", 
    "_onPrebattleEnter", 
    "_populate", 
    "getActiveHint", 
    "onHideComplete", 
    "onPlaySound", 
    "removeBtnHint", 
    "setBtnHint", 
    "setPeriod"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleHintPanelMeta.BattleHintPanelMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__getActiveHintData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__invalidateBtnHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__makeHotKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__prepareAndShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isRemoved)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._createPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._finiPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._initPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._onPrebattleEnter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.getActiveHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.onHideComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.onPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.removeBtnHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, btnID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.setBtnHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, btnID, hintData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setDataS", 
    "as_toggleS", 
    "onHideComplete", 
    "onPlaySound"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.as_toggleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.onHideComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.onPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.GameplayStateID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ACCOUNT", 
    "ACCOUNT_ENTERING", 
    "ACCOUNT_EXITING", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ENTERING", 
    "AVATAR_EXITING", 
    "AVATAR_SHOW_GUI", 
    "BATTLE", 
    "BATTLE_REPLAY", 
    "BATTLE_REPLAY_FINISHED", 
    "BATTLE_REPLAY_LOADING", 
    "BATTLE_REPLAY_NEXT", 
    "BATTLE_REPLAY_PLAYING", 
    "BATTLE_REPLAY_REWIND", 
    "BATTLE_REPLAY_STARTING", 
    "BATTLE_REPLAY_VERSION_DIFFERS", 
    "LOGIN", 
    "OFFLINE", 
    "ONLINE", 
    "PREBATTLE", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_LOADING", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING", 
    "SYNCHRONIZATION", 
    "WAITING_MAIN_LOOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_HintPluginsCollection__onMappingChanged", 
    "setPeriod", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.shared.utils.plugins.PluginsCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection._HintPluginsCollection__onMappingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.hideCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.hideTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PluginsCollection__initArgs", 
    "_PluginsCollection__parentObjRef", 
    "_PluginsCollection__plugins", 
    "_invoke", 
    "addPlugins", 
    "fini", 
    "getPlugin", 
    "init", 
    "removePlugins", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection._invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.addPlugins

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.removePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.onHideComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.onPlaySound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.as_toggleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleHintPanelMeta.BattleHintPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.getActiveHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._createPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__invalidateBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._finiPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__makeHotKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._onPrebattleEnter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._initPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.setBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.onPlaySound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.removeBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.onHideComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__prepareAndShowHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__getActiveHintData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.GameplayStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection - **INHERITS** -> gui.shared.utils.plugins.PluginsCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection._HintPluginsCollection__onMappingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.removePlugins (Runtime class dictionary)