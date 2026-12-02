# fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view
- **Objects:** 119
- **Updated:** 2026-12-02 10:59:47

## Objects

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/platoon/view/fun_platoon_members_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ChatSubview", 
    "FunAssetPacksMixin", 
    "FunRandomMembersView", 
    "FunSubModesWatcher", 
    "PrebattleTypes", 
    "R", 
    "SquadMembersView", 
    "absolute_import", 
    "backport", 
    "getPlatoonBonusState", 
    "hasDesiredSubMode"
  ]
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview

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

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__clearMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelController)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onInputCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__updateHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview.addMessageToView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview.onChannelControllerInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_FunRandomMembersView__onSubModeSelected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviews", 
    "_getTitle", 
    "_onFindPlayers", 
    "_prebattleType", 
    "_removeListeners", 
    "_setHeaderBg", 
    "_updateFindPlayersButton"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._FunRandomMembersView__onSubModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._onFindPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._setHeaderBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._updateFindPlayersButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.PrebattleTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLEROYAL", 
    "COMP7", 
    "COMP7LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUNRANDOM", 
    "MAPBOX", 
    "SQUAD", 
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

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.PrebattleTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.PrebattleTypes"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.R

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

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView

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

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onMinimized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, isSpeak)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFocusIn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isWindowOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._addSubviewToLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subview)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._convertSlotLabelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotLabelArray, slotLabelHtml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._createPremiumBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._createXpBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getActionButtonStateInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getEstimatedTimeInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getIsVehiclePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getLayoutStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getWTRStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._initWindowData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._initWindowModeSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onFindPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onInviteFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onLeavePlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onSwitchReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onToggleMuteAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setHeaderBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setModeSlotSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setNoBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setPlayerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._slotModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateFindPlayersButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateReadyButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.getPlatoonBonusState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.hasDesiredSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **INHERITS** -> messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onSend (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__removeListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__clearMessages (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__updateHeaderText (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__addMessage (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview.onChannelControllerInited (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__addListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview.addMessageToView (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onInputCleared (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.PrebattleTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.PrebattleTypes - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.PrebattleTypes._member_type_ (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._removeListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._addSubviewToLayout (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getEstimatedTimeInQueue (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getWTRStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getLayoutStyle (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setNoBonusInformation (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onHidden (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateHeader (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onShown (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateReadyButton (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setPlayerData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._addListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._initWindowData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._createXpBonusModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.createContextMenu (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._initWindowModeSpecificData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setModeSlotSpecificData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onLeavePlatoon (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._convertSlotLabelData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._viewModelClass (Runtime property descriptor)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._isCommander (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getTitle (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onInviteFriends (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onSwitchReady (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onMinimized (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onFindPlayers (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setBonusInformation (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.createPopOverContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.getPrbEntityType (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getActionButtonStateInfo (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onToggleMuteAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._slotModelClass (Runtime property descriptor)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setVehicleData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateFindPlayersButton (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateButtons (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateMembers (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.getPrebattleType (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._addSubviews (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setHeaderBg (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._hasFreeSlot (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getIsVehiclePremium (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__getClientID (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._createPremiumBonusModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getPlatoonSlotsData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._addSubviews (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._setHeaderBg (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._FunRandomMembersView__onSubModeSelected (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._removeListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._onFindPlayers (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._addListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._getTitle (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._updateFindPlayersButton (Runtime class dictionary)