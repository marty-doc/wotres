# gui.Scaleform.daapi.view.common.waiting_transitions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.common.waiting_transitions
- **Objects:** 73
- **Updated:** 2026-12-02 11:00:58

## Objects

### gui.Scaleform.daapi.view.common.waiting_transitions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/common/waiting_transitions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "ExternalFlashComponent", 
    "ExternalFlashSettings", 
    "GameEvent", 
    "ISettingsCore", 
    "IWaitingWidget", 
    "R", 
    "ROOT_SWF_CONSTANTS", 
    "SCALEFORM", 
    "TransitionMode", 
    "WaitingTransition", 
    "WaitingTransitionMeta", 
    "_DEFAULT_MOVIE_BACKGROUND_ALPHA", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ExternalFlashComponent__invokeUnregisterEvent", 
    "_ExternalFlashComponent__tryToInvokeRegisterEvent", 
    "afterCreate", 
    "alias", 
    "close", 
    "createExternalComponent", 
    "getScale", 
    "getSize", 
    "invokeRegisterComponentForReplay", 
    "owner", 
    "setOwner", 
    "setScale", 
    "setSize", 
    "startPlugins"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
    "gui.Scaleform.daapi.view.external_components.IExternalFlashComponent"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.afterCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.createExternalComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.getScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.getSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.invokeRegisterComponentForReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.owner

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.setOwner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, owner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.setScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.setSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.startPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ExternalFlashSettings(alias, url, rootPath, initCallback)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alias", 
    "initCallback", 
    "rootPath", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ExternalFlashSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ExternalFlashSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.alias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.initCallback

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.rootPath

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.url

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.GameEvent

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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore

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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "cancelCallback", 
    "hideWaiting", 
    "setBackgroundImage", 
    "setCallback", 
    "showWaiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.setCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.showWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.R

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

### gui.Scaleform.daapi.view.common.waiting_transitions.ROOT_SWF_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_CROSSHAIRS_REGISTER_CALLBACK", 
    "BATTLE_VEHICLE_MARKERS_REGISTER_CALLBACK", 
    "WAITING_TRANSITION_CALLBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.TransitionMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "PERMANENT_MESSAGE", 
    "SHOW_BACKGROUND", 
    "TRIGGER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_WaitingTransition__onAppResolutionChanged", 
    "_WaitingTransition__setupBackground", 
    "afterCreate", 
    "beforeDelete", 
    "hideWaiting", 
    "isInTransitionMode", 
    "setTransitionMode", 
    "settingsCore", 
    "showWaiting"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta", 
    "skeletons.gui.app_loader.IWaitingWidget"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition._WaitingTransition__onAppResolutionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition._WaitingTransition__setupBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.afterCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.beforeDelete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.isInTransitionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.setTransitionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.showWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_hideBGS", 
    "as_setTransitionTextS", 
    "as_showBGS", 
    "as_updateStageS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_hideBGS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_setTransitionTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_showBGS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_updateStageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta"
}

### gui.Scaleform.daapi.view.common.waiting_transitions._DEFAULT_MOVIE_BACKGROUND_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.common.waiting_transitions._logger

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

- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **INHERITS** -> gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **INHERITS** -> gui.Scaleform.daapi.view.external_components.IExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.afterCreate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.getSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.owner (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.startPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.invokeRegisterComponentForReplay (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.createExternalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.setOwner (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.setSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.waiting_transitions - **IMPORTS** -> SCALEFORM (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition - **INHERITS** -> gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition - **INHERITS** -> gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition - **INHERITS** -> skeletons.gui.app_loader.IWaitingWidget (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.afterCreate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.isInTransitionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.setTransitionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition._WaitingTransition__onAppResolutionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.beforeDelete (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition._WaitingTransition__setupBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ROOT_SWF_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.TransitionMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.waiting_transitions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_setTransitionTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_updateStageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_showBGS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_hideBGS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.setCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.setBackgroundImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.rootPath (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.initCallback (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.confirmChanges (Runtime class dictionary)