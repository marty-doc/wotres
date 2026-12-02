# grinch.gui.impl.lobby.platoon.grinch_platoon_members_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.impl.lobby.platoon.grinch_platoon_members_view
- **Objects:** 121
- **Updated:** 2026-12-02 11:00:30

## Objects

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/lobby/platoon/grinch_platoon_members_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ChatSubview", 
    "Enum", 
    "GrinchMembersView", 
    "PLAYER_GUI_STATUS", 
    "R", 
    "SlotModel", 
    "SquadMembersView", 
    "_PrebattleTypes", 
    "absolute_import", 
    "backport", 
    "i18n"
  ]
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview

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

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__clearMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelController)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onInputCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__updateHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview.addMessageToView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview.onChannelControllerInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addSubviews", 
    "_getTitle", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_layoutID", 
    "_onFindPlayers", 
    "_onLoading", 
    "_prebattleType", 
    "_setPlayerData"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._getWindowInfoTooltipHeaderAndBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._onFindPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._setPlayerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.PLAYER_GUI_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLE", 
    "CREATOR", 
    "LOCKED", 
    "NORMAL", 
    "READY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.R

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

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel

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

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getErrorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getEstimatedTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getInfoText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsSearching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getPlayerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSearchStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSlotLabelElements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSlotLabelElementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.player

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setErrorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setEstimatedTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setInfoText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsSearching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setSearchStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setSlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setSlotLabelElements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView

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

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onMinimized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, isSpeak)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFocusIn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isWindowOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._addSubviewToLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subview)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._convertSlotLabelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotLabelArray, slotLabelHtml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._createPremiumBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._createXpBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getActionButtonStateInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getEstimatedTimeInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getIsVehiclePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getLayoutStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getWTRStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._initWindowData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._initWindowModeSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onFindPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onInviteFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onLeavePlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onSwitchReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onToggleMuteAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setHeaderBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setModeSlotSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setNoBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setPlayerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._slotModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateFindPlayersButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateReadyButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view._PrebattleTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GRINCH", 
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

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view._PrebattleTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view._PrebattleTypes"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view._PrebattleTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view._PrebattleTypes - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view._PrebattleTypes._member_type_ (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._addSubviews (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._onFindPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._setPlayerData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._getTitle (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.PLAYER_GUI_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum._convert (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._removeListeners (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._addSubviewToLayout (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getEstimatedTimeInQueue (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getWTRStatus (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getLayoutStyle (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setNoBonusInformation (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onHidden (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateHeader (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onShown (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateReadyButton (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setPlayerData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._addListeners (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._initWindowData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._createXpBonusModel (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.createContextMenu (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._initWindowModeSpecificData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setModeSlotSpecificData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onLeavePlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._convertSlotLabelData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._viewModelClass (Runtime property descriptor)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._isCommander (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getTitle (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onInviteFriends (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onSwitchReady (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onMinimized (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onFindPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setBonusInformation (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.createPopOverContent (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.getPrbEntityType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getActionButtonStateInfo (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onToggleMuteAll (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._slotModelClass (Runtime property descriptor)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setVehicleData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateFindPlayersButton (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateButtons (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateMembers (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.getPrebattleType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._addSubviews (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setHeaderBg (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._hasFreeSlot (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getIsVehiclePremium (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__getClientID (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._createPremiumBonusModel (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getPlatoonSlotsData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **INHERITS** -> messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onSend (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__removeListeners (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__clearMessages (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__updateHeaderText (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__addMessage (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview.onChannelControllerInited (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__addListeners (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview.addMessageToView (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onInputCleared (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setSearchStartTime (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsSearching (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getInfoText (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSlotLabelElements (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsInBattle (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setInfoText (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSearchStartTime (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getEstimatedTime (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.player (Runtime property descriptor)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getPrebattleType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setEstimatedTime (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setErrorType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsDisabled (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsEmpty (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setPrebattleType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setSlotId (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setSlotLabelElements (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsInBattle (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsDisabled (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsSearching (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSlotId (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getErrorType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsEmpty (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getPlayerType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSlotLabelElementsType (Runtime class dictionary)