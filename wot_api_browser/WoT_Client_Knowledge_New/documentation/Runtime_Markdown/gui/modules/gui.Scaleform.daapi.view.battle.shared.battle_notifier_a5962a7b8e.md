# gui.Scaleform.daapi.view.battle.shared.battle_notifier

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.battle_notifier
- **Objects:** 96
- **Updated:** 2026-12-02 11:00:43

## Objects

### gui.Scaleform.daapi.view.battle.shared.battle_notifier

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_notifier.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleNotifier", 
    "BattleNotifierView", 
    "GAME", 
    "IArenaLoadCtrlListener", 
    "IBattleNotifierListener", 
    "ILobbyContext", 
    "ISettingsCore", 
    "InjectComponentAdaptor", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattleNotifier__isArenaLoaded", 
    "_BattleNotifier__isEnabledByServer", 
    "_BattleNotifier__onSettingsChanged", 
    "_dispose", 
    "_makeInjectView", 
    "_onPopulate", 
    "_updateInjectedViewState", 
    "arenaLoadCompleted", 
    "lobbyContext", 
    "resultsNotificationReceived", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener", 
    "gui.battle_control.controllers.battle_notifier_ctrl.IBattleNotifierListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._BattleNotifier__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._updateInjectedViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier.resultsNotificationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_BattleNotifierView__arenaLoaded", 
    "_BattleNotifierView__onPrebattleStateReached", 
    "_BattleNotifierView__onResultShown", 
    "_BattleNotifierView__prebattleStateReached", 
    "_BattleNotifierView__resultsQueue", 
    "_BattleNotifierView__uiReadyForData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillComponentModel", 
    "_finalize", 
    "_initialize", 
    "_sendNotificationData", 
    "addBattleResults", 
    "arenaLoadCompleted", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._BattleNotifierView__onPrebattleStateReached

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._BattleNotifierView__onResultShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._fillComponentModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._sendNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView.addBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.GAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.IArenaLoadCtrlListener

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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.IArenaLoadCtrlListener.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.IArenaLoadCtrlListener"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.IBattleNotifierListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "resultsNotificationReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.IBattleNotifierListener.resultsNotificationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.IBattleNotifierListener"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor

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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._addInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._createInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._destroyInjected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._injectView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._removeInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.getInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.isFlashComponentRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.unregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.battle_notifier - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._sendNotificationData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._BattleNotifierView__onResultShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView.arenaLoadCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._BattleNotifierView__onPrebattleStateReached (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView.addBattleResults (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._fillComponentModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **INHERITS** -> gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier - **INHERITS** -> gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier - **INHERITS** -> gui.battle_control.controllers.battle_notifier_ctrl.IBattleNotifierListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._BattleNotifier__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._updateInjectedViewState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier.arenaLoadCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier.resultsNotificationReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.IBattleNotifierListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.IBattleNotifierListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.IBattleNotifierListener.resultsNotificationReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.IArenaLoadCtrlListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.IArenaLoadCtrlListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_notifier.IArenaLoadCtrlListener.arenaLoadCompleted (Runtime class dictionary)