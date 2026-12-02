# holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip
- **Objects:** 59
- **Updated:** 2026-12-02 11:19:32

## Objects

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_friends_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BestFriendsDataKeys", 
    "HoFriendsTooltipModel", 
    "IFriendServiceController", 
    "NyFriendsTooltip", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.BestFriendsDataKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IS_REMOVED", 
    "RESOURCES_COOLDOWN", 
    "SPA_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getCooldown", 
    "getPayload", 
    "getType", 
    "setCooldown", 
    "setPayload", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.getPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.setCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.setPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_NyFriendsTooltip__cooldown", 
    "_NyFriendsTooltip__friendsService", 
    "_NyFriendsTooltip__getCooldown", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip._NyFriendsTooltip__cooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (timeTill)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip._NyFriendsTooltip__getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, friendId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

## Relationships

- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.setCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.setPayload (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.getPayload (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.getCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.BestFriendsDataKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip._NyFriendsTooltip__getCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip._NyFriendsTooltip__cooldown (Runtime class dictionary)