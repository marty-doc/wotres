# gui.shared.gui_items.processors.offers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.processors.offers
- **Objects:** 70
- **Updated:** 2026-12-02 11:16:52

## Objects

### gui.shared.gui_items.processors.offers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/offers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BattleMattersOfferProcessor", 
    "BigWorld", 
    "ISystemMessages", 
    "MessageConfirmator", 
    "Processor", 
    "QuestAchievesFormatter", 
    "RES_FAILURE", 
    "RES_SUCCESS", 
    "ReceiveGiftConfirmator", 
    "ReceiveMultipleOfferGiftsProcessor", 
    "ReceiveOfferGiftProcessor", 
    "SCH_CLIENT_MSG_TYPE", 
    "SystemMessages", 
    "Waiting", 
    "WinbackMultipleOfferProcessor", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "json", 
    "logging", 
    "makeI18nError", 
    "makeSuccess", 
    "partial"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.BattleMattersOfferProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_BattleMattersOfferProcessor__systemMessages", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.BattleMattersOfferProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.BattleMattersOfferProcessor"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.offers.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface, Store and Purchases

### gui.shared.gui_items.processors.offers.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, Damage and Destruction, User Interface, Store and Purchases

### gui.shared.gui_items.processors.offers.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, User Interface, Store and Purchases

### gui.shared.gui_items.processors.offers.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.offers.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, User Interface, Store and Purchases

### gui.shared.gui_items.processors.offers.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, User Interface, Store and Purchases

### gui.shared.gui_items.processors.offers.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, User Interface, Store and Purchases

### gui.shared.gui_items.processors.offers.MessageConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.MessageConfirmator._makeMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.MessageConfirmator"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Processor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation, Store and Purchases

### gui.shared.gui_items.processors.offers.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.offers.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_QuestAchievesFormatter__extractBadges", 
    "_QuestAchievesFormatter__extractPets", 
    "_QuestAchievesFormatter__goodiesCache", 
    "_QuestAchievesFormatter__lobbyContext", 
    "_QuestAchievesFormatter__lootboxSystem", 
    "_QuestAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_c11nService", 
    "_extractAchievements", 
    "_itemsCache", 
    "_processDogTags", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._processDogTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dogTags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._processLootBoxToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.RES_FAILURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.RES_SUCCESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.ReceiveGiftConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_gfMakeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.MessageConfirmator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.ReceiveGiftConfirmator._gfMakeMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveGiftConfirmator"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ERROR_CODE_MULTI_ERROR", 
    "ERROR_DEFAULT_KEY", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.offers.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.WinbackMultipleOfferProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_WinbackMultipleOfferProcessor__systemMessages", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.WinbackMultipleOfferProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.offers.WinbackMultipleOfferProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.makeI18nError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.offers.partial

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

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

## Relationships

- gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ReceiveGiftConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.MessageConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.ReceiveGiftConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.ReceiveGiftConfirmator._gfMakeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.offers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.offers.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.isOpened (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.rollback (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.show (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.snapshort (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.close (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.hide (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.resume (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.isVisible (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.suspend (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.gui_items.processors.offers - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.processors.offers.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.offers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.offers.MessageConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.MessageConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.MessageConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.WinbackMultipleOfferProcessor - **INHERITS** -> gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.WinbackMultipleOfferProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.WinbackMultipleOfferProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.offers - **IMPORTS** -> json (Runtime module namespace reference)
- gui.shared.gui_items.processors.offers.BattleMattersOfferProcessor - **INHERITS** -> gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.BattleMattersOfferProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.BattleMattersOfferProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.offers.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.ISystemMessages - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.ISystemMessages.init (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ISystemMessages - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.offers.ISystemMessages.proto (Runtime property descriptor)
- gui.shared.gui_items.processors.offers.ISystemMessages - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.ISystemMessages.destroy (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ISystemMessages - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ISystemMessages - **DECLARES_METHOD** -> gui.shared.gui_items.processors.offers.ISystemMessages.pushI18nMessage (Runtime class dictionary)