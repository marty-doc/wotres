# gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler
- **Objects:** 63
- **Updated:** 2026-12-02 11:04:11

## Objects

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BasePbhSubSystem", 
    "DefaultFadingCover", 
    "EVENT_BUS_SCOPE", 
    "FadeManager", 
    "FadingCoverWindow", 
    "GameEvent", 
    "PbhWindowHandler", 
    "PrebattleHighlightsEventLogger", 
    "WindowLayer", 
    "Windowing", 
    "_PreloadedFadeManager", 
    "_logger", 
    "absolute_import", 
    "await_callback", 
    "g_eventBus", 
    "getPrebattleHighlightsWindow", 
    "logging", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "isReady", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.startFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.stopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem"
}

**Additional Topics:** Events and Handlers, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem"
}

**Additional Topics:** Events and Handlers, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fadingCompleteHandler", 
    "_finalize", 
    "_onComplete", 
    "_onLoading", 
    "fadeIn", 
    "fadeOut", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "gui.impl.common.fade_manager.ICover"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover._fadingCompleteHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover.fadeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover.fadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_appLoader", 
    "_bringToFront", 
    "_coverFactory", 
    "_currentWindow", 
    "_doHide", 
    "_doShow", 
    "_gui", 
    "_isDestroyed", 
    "_layer", 
    "_semaphore", 
    "_transit", 
    "_windowStatusChanged", 
    "destroy", 
    "hide", 
    "hideImmediately", 
    "isAnimating", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._bringToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, framesLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._doHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._doShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._transit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._windowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager"
}

**Additional Topics:** Platform and System Integration, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.hideImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.isAnimating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cover", 
    "_preloaded", 
    "fadeIn", 
    "fadeOut", 
    "preload"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow._cover

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow.fadeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow.fadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow.preload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.GameEvent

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

**Additional Topics:** Events and Handlers, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_PbhWindowHandler__handleBattleLoading", 
    "_PbhWindowHandler__onPBHWindowReady", 
    "_PbhWindowHandler__onWindowAccessibilityChanged", 
    "_PbhWindowHandler__preload", 
    "clear", 
    "forceStopFlow", 
    "inFade", 
    "isReady", 
    "preload", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "toggleFadeManager", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__handleBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__onPBHWindowReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__onWindowAccessibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAccessible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__preload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.forceStopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.inFade

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.preload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.startFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.stopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.toggleFadeManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "logSkipViewingEvent", 
    "logStartViewingAction", 
    "logStopViewingAction", 
    "logUnfocusClientEvent", 
    "reset"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logSkipViewingEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger"
}

**Additional Topics:** Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logStartViewingAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger"
}

**Additional Topics:** Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logStopViewingAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger"
}

**Additional Topics:** Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logUnfocusClientEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger"
}

**Additional Topics:** Events and Handlers, Battle Logic, Client-Server Communication, Entities and Components

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger"
}

**Additional Topics:** Events and Handlers, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_doShow", 
    "hideImmediately", 
    "preload"
  ], 
  "bases": [
    "gui.impl.common.fade_manager.FadeManager"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager._doShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager.hideImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager.preload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._logger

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Battle Logic, Client-Server Communication, Entities and Components

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.getPrebattleHighlightsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow.preload (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow._cover (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow.fadeOut (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow.fadeIn (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._doHide (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.show (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._windowStatusChanged (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.hideImmediately (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._bringToFront (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._doShow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.hide (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._transit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.isAnimating (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.destroy (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **INHERITS** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.preload (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__onPBHWindowReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.inFade (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.forceStopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__onWindowAccessibilityChanged (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__preload (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__handleBattleLoading (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.toggleFadeManager (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.reset (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logStartViewingAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logSkipViewingEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logStopViewingAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logUnfocusClientEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager - **INHERITS** -> gui.impl.common.fade_manager.FadeManager (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager.preload (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager._doShow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager.hideImmediately (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler - **IMPORTS** -> Windowing (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover - **INHERITS** -> gui.impl.common.fade_manager.ICover (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover._fadingCompleteHandler (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover._finalize (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover._onLoading (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover.fadeOut (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover.viewModel (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover.fadeIn (Runtime class dictionary)