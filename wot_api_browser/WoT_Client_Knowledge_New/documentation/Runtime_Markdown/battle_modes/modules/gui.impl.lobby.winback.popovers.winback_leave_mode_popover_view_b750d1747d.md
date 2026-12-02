# gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view
- **Objects:** 50
- **Updated:** 2026-12-02 11:14:10

## Objects

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/winback/popovers/winback_leave_mode_popover_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IWinbackController", 
    "ModeInfoTooltip", 
    "ModeSelectorPopoverEvent", 
    "PopOverViewImpl", 
    "R", 
    "ViewFlags", 
    "ViewSettings", 
    "WINBACK_BATTLE_TOKEN_DRAW_REASON", 
    "Winback", 
    "WinbackLeaveModePopoverView", 
    "WinbackLeaveModePopoverViewModel", 
    "dependency", 
    "g_eventBus", 
    "leaveWinbackMode", 
    "selectRandom", 
    "setWinbackSetting"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ModeInfoTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ModeSelectorPopoverEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "NAME"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.PopOverViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.PopOverViewImpl.isCloseBtnVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.PopOverViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewFlags"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WINBACK_BATTLE_TOKEN_DRAW_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "MANUAL", 
    "REGULAR", 
    "SQUAD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WINBACK_BATTLE_TOKEN_DRAW_REASON._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WINBACK_BATTLE_TOKEN_DRAW_REASON"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.Winback

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_SELECTOR_SETTINGS_BULLET_SHOWN", 
    "COMPLETED_STARTING_QUEST_COUNT", 
    "INTRO_SHOWN", 
    "WINBACK_SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_WinbackLeaveModePopoverView__onClick", 
    "_WinbackLeaveModePopoverView__updateBulletSetting", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onLoading", 
    "_winbackController", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__updateBulletSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getBattlesCount", 
    "onClick", 
    "setBattlesCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel.setBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.leaveWinbackMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.selectRandom

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.setWinbackSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ModeSelectorPopoverEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ModeInfoTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._finalize (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._onLoading (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView.viewModel (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__updateBulletSetting (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__onClick (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._getEvents (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.PopOverViewImpl - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.PopOverViewImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel.setBattlesCount (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.Winback - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WINBACK_BATTLE_TOKEN_DRAW_REASON - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WINBACK_BATTLE_TOKEN_DRAW_REASON - **DECLARES_METHOD** -> gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WINBACK_BATTLE_TOKEN_DRAW_REASON._member_type_ (Runtime class dictionary)