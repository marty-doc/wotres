# last_stand.gui.impl.lobby.platoon_members_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.platoon_members_view
- **Objects:** 226
- **Updated:** 2026-12-02 11:20:58

## Objects

### last_stand.gui.impl.lobby.platoon_members_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BonusState", 
    "CURRENT_QUEUE_TYPE_KEY", 
    "ChatSubview", 
    "DEFAULT_UNIT_DIFFICULTY_LEVELS", 
    "DifficultyDropdownItemModel", 
    "DifficultyLevel", 
    "ExtMembersView", 
    "ExtMembersWindowModel", 
    "IDifficultyLevelController", 
    "IGlobalListener", 
    "IUnitListener", 
    "PREBATTLE_ACTION_NAME", 
    "PrebattleTypes", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "R", 
    "SlotModel", 
    "SquadActionButtonStateVO", 
    "SquadMembersView", 
    "UNIT_DIFFICULTY_LEVELS_KEY", 
    "UNIT_LS_EXTRA_DATA_KEY", 
    "UNIT_RESTRICTION", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "closeViewsByID", 
    "dependency", 
    "getPlatoonSlotsData", 
    "i18n", 
    "isViewLoaded", 
    "slotsPlayerSortKey", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.BonusState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "NO_BONUS", 
    "PREM_CREDITS_BONUS", 
    "SQUAD_CREDITS_BONUS", 
    "XP_BONUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.CURRENT_QUEUE_TYPE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

currentQueueType

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_ChatSubview__addListeners", 
    "_ChatSubview__addMessage", 
    "_ChatSubview__anonymizerController", 
    "_ChatSubview__clearMessages", 
    "_ChatSubview__onAnonymizerStateChanged", 
    "_ChatSubview__onChannelControllerChanged", 
    "_ChatSubview__onInputCleared", 
    "_ChatSubview__onSend", 
    "_ChatSubview__platoonCtrl", 
    "_ChatSubview__removeListeners", 
    "_ChatSubview__updateHeaderText", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "addMessageToView", 
    "onChannelControllerInited", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__clearMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelController)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onInputCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__updateHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview.addMessageToView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview.onChannelControllerInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getIsDisabled", 
    "getLabel", 
    "getShowWarningIcon", 
    "setId", 
    "setIsDisabled", 
    "setLabel", 
    "setShowWarningIcon"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getShowWarningIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setShowWarningIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyLevel._member_type_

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
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyLevel"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "_DROPDOWN_ORDER", 
    "_ExtMembersView__addPlayerDifficultyLevelNotification", 
    "_ExtMembersView__changeDifficulty", 
    "_ExtMembersView__getOrderedDropdownLevelsList", 
    "_ExtMembersView__initDifficultyDropdown", 
    "_ExtMembersView__isAvailableLevelForPlayers", 
    "_ExtMembersView__selectedLevel", 
    "_ExtMembersView__updateDropdownState", 
    "_ExtMembersView__updateLevelStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviews", 
    "_createHeaderInfoTooltip", 
    "_difficultyCtrl", 
    "_getActionButtonStateInfo", 
    "_getBonusState", 
    "_getPlatoonSlotsData", 
    "_getTitle", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_hasFreeSlots", 
    "_initWindowModeSpecificData", 
    "_layoutID", 
    "_onLoading", 
    "_onSwitchReady", 
    "_prebattleType", 
    "_removeListeners", 
    "_setBonusInformation", 
    "_slotModelClass", 
    "_updateCommandersDifficultyLevel", 
    "_updateFindPlayersButton", 
    "_updateMembers", 
    "_viewModelClass", 
    "getPrebattleType", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__addPlayerDifficultyLevelNotification

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__changeDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__getOrderedDropdownLevelsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__initDifficultyDropdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__isAvailableLevelForPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__selectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__updateDropdownState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__updateLevelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._createHeaderInfoTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getActionButtonStateInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getBonusState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getWindowInfoTooltipHeaderAndBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._hasFreeSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._initWindowModeSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._onSwitchReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._setBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._slotModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._updateCommandersDifficultyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._updateFindPlayersButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._updateMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerRolesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, pPermissions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "eventDifficulty", 
    "getEventDifficultyType", 
    "getHasFreeSlots", 
    "getIsCommander", 
    "getIsInSearch", 
    "getSelectedDifficulty", 
    "getSelectionDisabled", 
    "setHasFreeSlots", 
    "setIsCommander", 
    "setIsInSearch", 
    "setSelectedDifficulty", 
    "setSelectionDisabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.platoon.members_window_model.MembersWindowModel"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.eventDifficulty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getEventDifficultyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getHasFreeSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getIsCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getIsInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getSelectedDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getSelectionDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setHasFreeSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setIsCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setIsInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setSelectedDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setSelectionDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getCurrentQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getLastSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getLevelsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerNoLongerCreator", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitSettingChanged", 
    "onUnitSizeChanged", 
    "onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitCurfewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerBecomeCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerNoLongerCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerOnlineStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerProfileVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerRolesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, pPermissions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerVehDictChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitRejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitSearchFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vInfos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.platoon_members_view.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.PrebattleTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "LASTSTAND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.PrebattleTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.PrebattleTypes"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_initialize", 
    "getErrorType", 
    "getEstimatedTime", 
    "getInfoText", 
    "getIsDisabled", 
    "getIsEmpty", 
    "getIsInBattle", 
    "getIsSearching", 
    "getPlayerType", 
    "getPrebattleType", 
    "getSearchStartTime", 
    "getSlotId", 
    "getSlotLabelElements", 
    "getSlotLabelElementsType", 
    "player", 
    "setErrorType", 
    "setEstimatedTime", 
    "setInfoText", 
    "setIsDisabled", 
    "setIsEmpty", 
    "setIsInBattle", 
    "setIsSearching", 
    "setPrebattleType", 
    "setSearchStartTime", 
    "setSlotId", 
    "setSlotLabelElements"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getErrorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getEstimatedTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getInfoText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsSearching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getPlayerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSearchStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSlotLabelElements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSlotLabelElementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.player

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setErrorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setEstimatedTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setInfoText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsSearching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setSearchStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setSlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setSlotLabelElements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getArenaStateStr", 
    "_getIdleStateStr", 
    "_getLabel", 
    "_getReadyValidInSlotStateStr", 
    "_isEnabled"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.ActionButtonStateVO"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getArenaStateStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getIdleStateStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getReadyValidInSlotStateStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isValid, restriction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 78, 
  "attribute_names": [
    "_SquadMembersView__getActionButtonStateVO", 
    "_SquadMembersView__getClientID", 
    "_SquadMembersView__handleSetPrebattleCoolDown", 
    "_SquadMembersView__onAvailableTiersForSearchChanged", 
    "_SquadMembersView__onFocusChange", 
    "_SquadMembersView__onMinimized", 
    "_SquadMembersView__onPlayerSpeaking", 
    "_SquadMembersView__onServerSettingsChange", 
    "_SquadMembersView__onStatusChangedContextMenu", 
    "_SquadMembersView__onUserActionReceived", 
    "_SquadMembersView__onUsersReceived", 
    "_SquadMembersView__setPreBattleCarouselFocus", 
    "_SquadMembersView__setPreBattleCarouselOpened", 
    "_SquadMembersView__updateVoiceChatToggleState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviewToLayout", 
    "_addSubviews", 
    "_convertSlotLabelData", 
    "_createPremiumBonusModel", 
    "_createXpBonusModel", 
    "_eventsCache", 
    "_finalize", 
    "_getActionButtonStateInfo", 
    "_getEstimatedTimeInQueue", 
    "_getIsVehiclePremium", 
    "_getLayoutStyle", 
    "_getPlatoonSlotsData", 
    "_getTitle", 
    "_getWTRStatus", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_hasFreeSlot", 
    "_initWindowData", 
    "_initWindowModeSpecificData", 
    "_initialize", 
    "_isCommander", 
    "_itemsCache", 
    "_layoutID", 
    "_lobbyContext", 
    "_onFindPlayers", 
    "_onHidden", 
    "_onInviteFriends", 
    "_onLeavePlatoon", 
    "_onLoading", 
    "_onShown", 
    "_onSwitchReady", 
    "_onToggleMuteAll", 
    "_platoonCtrl", 
    "_prebattleType", 
    "_removeListeners", 
    "_setBonusInformation", 
    "_setHeaderBg", 
    "_setModeSlotSpecificData", 
    "_setNoBonusInformation", 
    "_setPlayerData", 
    "_setVehicleData", 
    "_slotModelClass", 
    "_updateButtons", 
    "_updateFindPlayersButton", 
    "_updateHeader", 
    "_updateMembers", 
    "_updateReadyButton", 
    "_viewModelClass", 
    "bwProto", 
    "createContextMenu", 
    "createPopOverContent", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "getPrebattleType", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, isSpeak)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFocusIn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isWindowOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._addSubviewToLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subview)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._convertSlotLabelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotLabelArray, slotLabelHtml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._createPremiumBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._createXpBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getActionButtonStateInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getIsVehiclePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getLayoutStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getWTRStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._initWindowData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._initWindowModeSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onFindPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onInviteFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onLeavePlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onSwitchReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onToggleMuteAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setHeaderBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setModeSlotSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setNoBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setPlayerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._slotModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateFindPlayersButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateReadyButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.UNIT_DIFFICULTY_LEVELS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_difficultyLevels

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.UNIT_LS_EXTRA_DATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_Data

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.UNIT_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### last_stand.gui.impl.lobby.platoon_members_view.closeViewsByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.getPlatoonSlotsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entity, queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.isViewLoaded

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.slotsPlayerSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon_members_view.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- last_stand.gui.impl.lobby.platoon_members_view.DifficultyLevel - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyLevel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.DifficultyLevel._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setShowWarningIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getId (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getShowWarningIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setId (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **INHERITS** -> messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onSend (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__removeListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__clearMessages (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__updateHeaderText (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__addMessage (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview.onChannelControllerInited (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__addListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview.addMessageToView (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onInputCleared (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._hasFreeSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._removeListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._initWindowModeSpecificData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerAdded (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._setBonusInformation (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerRolesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__updateDropdownState (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__addPlayerDifficultyLevelNotification (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getActionButtonStateInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._slotModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._createHeaderInfoTooltip (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerInfoChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__isAvailableLevelForPlayers (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__getOrderedDropdownLevelsList (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getBonusState (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__changeDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__initDifficultyDropdown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__selectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._addListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._updateMembers (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.getPrebattleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._addSubviews (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__updateLevelStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._updateCommandersDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getTitle (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._updateFindPlayersButton (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._onSwitchReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.platoon.members_window_model.MembersWindowModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setIsInSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getIsCommander (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setSelectionDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getIsInSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setIsCommander (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getSelectionDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getHasFreeSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getEventDifficultyType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.eventDifficulty (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setHasFreeSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setSearchStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsSearching (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getInfoText (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSlotLabelElements (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsInBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setInfoText (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSearchStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getEstimatedTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.player (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getPrebattleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setEstimatedTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setErrorType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsEmpty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setPrebattleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setSlotId (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setSlotLabelElements (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsInBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsSearching (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSlotId (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getErrorType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsEmpty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getPlayerType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSlotLabelElementsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.PrebattleTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.PrebattleTypes - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.PrebattleTypes._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._removeListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._addSubviewToLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getWTRStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getLayoutStyle (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setNoBonusInformation (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onHidden (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateHeader (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onShown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateReadyButton (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setPlayerData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._addListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._initWindowData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._createXpBonusModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._initWindowModeSpecificData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setModeSlotSpecificData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onLeavePlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._convertSlotLabelData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._isCommander (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getTitle (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onInviteFriends (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onSwitchReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onFindPlayers (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setBonusInformation (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getActionButtonStateInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onToggleMuteAll (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._slotModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setVehicleData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateFindPlayersButton (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateButtons (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateMembers (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.getPrebattleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._addSubviews (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setHeaderBg (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._hasFreeSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getIsVehiclePremium (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__getClientID (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._createPremiumBonusModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.BonusState - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.ActionButtonStateVO (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getIdleStateStr (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getReadyValidInSlotStateStr (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getArenaStateStr (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitRejoin (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)