# gui.shared.gui_items.processors.loot_boxes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.shared.gui_items.processors.loot_boxes
- **Objects:** 175
- **Updated:** 2026-12-02 11:16:50

## Objects

### gui.shared.gui_items.processors.loot_boxes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/loot_boxes.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "AcceptLootBoxRerollProcessor", 
    "AsyncReturn", 
    "BigWorld", 
    "Currency", 
    "ILootBoxSystemController", 
    "LootBoxAchievesFormatter", 
    "LootBoxGetInfoProcessor", 
    "LootBoxOpenProcessor", 
    "LootBoxSystemAchievesFormatter", 
    "LootBoxSystemOpenProcessor", 
    "Money", 
    "NotificationPriorityLevel", 
    "Processor", 
    "REROLLABLE_BOX_OPEN_COUNT", 
    "RerollLootBoxProcessor", 
    "ResetLootBoxSystemStatisticsProcessor", 
    "ResetStatsDialog", 
    "SyncValidator", 
    "SystemMessages", 
    "TimeFormatter", 
    "ZERO_MONEY", 
    "_LootBoxAvailableValidator", 
    "_SERVER_ERROR_TEXT_PATH", 
    "_TRANSACTION_SM_TYPE_TEMPLATE", 
    "_TRANSACTION_TEXT_PATH", 
    "_getAchievesFormatter", 
    "_logger", 
    "_makeBoxOpenSuccess", 
    "_makeEventError", 
    "absolute_import", 
    "addCompensation", 
    "applyAll", 
    "backport", 
    "collectLootBoxSystemFormatter", 
    "dependency", 
    "deprecated", 
    "dialogs", 
    "getMergedBonusesFromDicts", 
    "getServerUTCTime", 
    "getTextResource", 
    "logging", 
    "makeError", 
    "makeI18nError", 
    "makeLocalServerTime", 
    "makeStopRerollTokenID", 
    "makeSuccess", 
    "plugins", 
    "preformatRewardsInfo", 
    "viewvalues", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_AcceptLootBoxRerollProcessor__lootBoxes", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.loot_boxes.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.loot_boxes.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Currency"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.loot_boxes.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Currency"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_extractAchievements", 
    "_processTokens"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter._extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.LootBoxGetInfoProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.LootBoxGetInfoProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxGetInfoProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LootBoxOpenProcessor__getCompensationValue", 
    "_errorHandler", 
    "_getCount", 
    "_getLootBox", 
    "_preformatCompensationValue", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._LootBoxOpenProcessor__getCompensationValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._getLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._preformatCompensationValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BULLET", 
    "_LootBoxSystemAchievesFormatter__getLootBoxString", 
    "_LootBoxSystemAchievesFormatter__itemsCache", 
    "_processTokens", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter._LootBoxSystemAchievesFormatter__getLootBoxString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, token, tokenData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, Missions and Objectives

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_LootBoxSystemOpenProcessor__lootBoxes", 
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, Events and Handlers

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, Events and Handlers

### gui.shared.gui_items.processors.loot_boxes.Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.loot_boxes.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.loot_boxes.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.loot_boxes.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.loot_boxes.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.loot_boxes.Processor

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.loot_boxes.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.loot_boxes.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.REROLLABLE_BOX_OPEN_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RerollLootBoxProcessor__lootBoxes", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ResetLootBoxSystemStatisticsProcessor__dialogConfirmator", 
    "_ResetLootBoxSystemStatisticsProcessor__showResetStatsDialog", 
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Statistics and Analytics, Platform and System Integration, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._ResetLootBoxSystemStatisticsProcessor__dialogConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor"
}

**Additional Topics:** Statistics and Analytics, Platform and System Integration, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._ResetLootBoxSystemStatisticsProcessor__showResetStatsDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor"
}

**Additional Topics:** Statistics and Analytics, Platform and System Integration, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor"
}

**Additional Topics:** Statistics and Analytics, Platform and System Integration, Equipment and Consumables, Events and Handlers

### gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor"
}

**Additional Topics:** Statistics and Analytics, Platform and System Integration, Client-Server Communication, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "DEFAULT_DIMMER_ALPHA", 
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_ResetStatsDialog__isEventAvailable", 
    "_ResetStatsDialog__lootBoxes", 
    "_ResetStatsDialog__onAvailabilityChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addButton", 
    "_buildButton", 
    "_buildResourcesParams", 
    "_dumpResourcesParams", 
    "_getEvents", 
    "_onAction", 
    "_onLoading", 
    "_setButtons", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._ResetStatsDialog__isEventAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._ResetStatsDialog__onAvailabilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._addButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, monoButton)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._buildButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._buildResourcesParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._dumpResourcesParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._setButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

### gui.shared.gui_items.processors.loot_boxes.SyncValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ProcessorPlugin"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.SyncValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.SyncValidator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.loot_boxes.SyncValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.SyncValidator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes._LootBoxAvailableValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_lootBoxes", 
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes._LootBoxAvailableValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes._LootBoxAvailableValidator"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.loot_boxes._TRANSACTION_SM_TYPE_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LootBox{}Transaction

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.loot_boxes._getAchievesFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes._makeBoxOpenSuccess

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes._makeEventError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (errStr, eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.addCompensation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.applyAll

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.collectLootBoxSystemFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### gui.shared.gui_items.processors.loot_boxes.deprecated

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.getMergedBonusesFromDicts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusesList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.getTextResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.loot_boxes.makeError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.makeI18nError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.makeLocalServerTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.makeStopRerollTokenID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (boxID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.preformatRewardsInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.loot_boxes.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### gui.shared.gui_items.processors.loot_boxes.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

## Relationships

- gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._ResetLootBoxSystemStatisticsProcessor__showResetStatsDialog (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._ResetLootBoxSystemStatisticsProcessor__dialogConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxGetInfoProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.LootBoxGetInfoProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxGetInfoProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.loot_boxes - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._ResetStatsDialog__onAvailabilityChanged (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog.viewModel (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._dumpResourcesParams (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._onAction (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._addButton (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._getEvents (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog.VIEW_MODEL (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._ResetStatsDialog__isEventAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._buildResourcesParams (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._onLoading (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._buildButton (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._setButtons (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter._extractAchievements (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter._processTokens (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.loot_boxes.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor - **INHERITS** -> gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.loot_boxes.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.processors.loot_boxes.SyncValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.SyncValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.SyncValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.SyncValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.SyncValidator.validate (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.loot_boxes.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.loot_boxes.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.loot_boxes.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.get (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.loot_boxes.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.loot_boxes.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.loot_boxes.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.loot_boxes.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.items (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._getLootBox (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._preformatCompensationValue (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._LootBoxOpenProcessor__getCompensationValue (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._getCount (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter._processTokens (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter._LootBoxSystemAchievesFormatter__getLootBoxString (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes._LootBoxAvailableValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes._LootBoxAvailableValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes._LootBoxAvailableValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.loot_boxes.Currency.convertExternal (Runtime class dictionary)