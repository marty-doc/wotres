# gui.impl.lobby.platoon.view.subview.platoon_chat_subview

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.platoon.view.subview.platoon_chat_subview
- **Objects:** 141
- **Updated:** 2026-12-02 11:13:08

## Objects

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ChatMessageModel", 
    "ChatModel", 
    "ChatSubview", 
    "GFChannelViewInterface", 
    "IAnonymizerController", 
    "IPlatoonController", 
    "LobbyMessageBuilder", 
    "R", 
    "TimeFormatter", 
    "ViewImpl", 
    "ViewSettings", 
    "_R_SQUAD", 
    "_logger", 
    "backport", 
    "dependency", 
    "g_settings", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getKey", 
    "getPlayerNameType", 
    "getTextType", 
    "getTimeStampType", 
    "playerName", 
    "setKey", 
    "text", 
    "timeStamp"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getPlayerNameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getTextType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getTimeStampType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.playerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.setKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.text

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.timeStamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getCanClearInput", 
    "getHeaderExtraInfoType", 
    "getMessages", 
    "getMessagesType", 
    "headerExtraInfo", 
    "onInputCleared", 
    "onSend", 
    "setCanClearInput", 
    "setMessages"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getCanClearInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getHeaderExtraInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getMessagesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.headerExtraInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.setCanClearInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.setMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview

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

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__clearMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onAnonymizerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onChannelControllerChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelController)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onInputCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__updateHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview.addMessageToView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview.onChannelControllerInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "addMessageToView", 
    "onChannelControllerInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface.addMessageToView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface.onChannelControllerInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onStateChanged", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isAnonymized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isRestricted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.setAnonymized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Security and Validation

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Store and Purchases

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "build", 
    "getGroup", 
    "getGuiType", 
    "lobbyContext", 
    "setGroup", 
    "setGuiType", 
    "setName", 
    "setText", 
    "setTime", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.getGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.R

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

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl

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

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings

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

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview._R_SQUAD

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

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

## Relationships

- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface.onChannelControllerInited (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface.addMessageToView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.getGuiType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setGroup (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setText (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setGuiType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.build (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.getGroup (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **INHERITS** -> messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onSend (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__clearMessages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onAnonymizerStateChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__updateHeaderText (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onChannelControllerChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__addMessage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview.onChannelControllerInited (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview.addMessageToView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onInputCleared (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isAnonymized (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isRestricted (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isInBattle (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.setAnonymized (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.playerName (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.text (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getTimeStampType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getKey (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.setKey (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.timeStamp (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getTextType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getPlayerNameType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.setCanClearInput (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.setMessages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getHeaderExtraInfoType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getMessagesType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getMessages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.headerExtraInfo (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getCanClearInput (Runtime class dictionary)