# gui.lootbox_system.base.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.lootbox_system.base.utils
- **Objects:** 132
- **Updated:** 2026-12-02 11:14:33

## Objects

### gui.lootbox_system.base.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lootbox_system/base/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "AcceptLootBoxRerollProcessor", 
    "AwardsManager", 
    "BigWorld", 
    "COUNTRY_CODES_FOR_EXTERNAL_LOOT_LIST", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "IItemsCache", 
    "ILootBoxSystemController", 
    "LOOT_BOXES_OPEN_ANIMATION_ENABLED", 
    "LootBoxSystemOpenProcessor", 
    "NotificationPriorityLevel", 
    "REQ_CRITERIA", 
    "REROLLABLE_BOX_OPEN_COUNT", 
    "REROLL_STOP_TOKEN_PREFIX", 
    "RerollLootBoxProcessor", 
    "SystemMessages", 
    "TYPE_CHECKING", 
    "_getVehiclesForStylePreview", 
    "_logger", 
    "_openRerollableBox", 
    "_pushOpeningErrorEvent", 
    "absolute_import", 
    "acceptRerollableBoxRewards", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "events", 
    "findFirst", 
    "first", 
    "g_currentVehicle", 
    "g_eventBus", 
    "getInfoPageSettings", 
    "getIntroVideoUrl", 
    "getIsAnimationActive", 
    "getIsShowIntro", 
    "getIsStartFinishNotificationsVisible", 
    "getLootboxStatisticsKey", 
    "getOpeningOptions", 
    "getPreferredBox", 
    "getShopOverlayUrl", 
    "getShopURL", 
    "getSystemSettings", 
    "getTextResource", 
    "getVehicleForStyle", 
    "hasStopRerollToken", 
    "isCountryForShowingExternalLootList", 
    "isShopVisible", 
    "logging", 
    "openBoxes", 
    "openExternalLootList", 
    "random", 
    "setIsAnimationActive", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor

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

**Additional Topics:** Platform and System Integration, User Interface

### gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, User Interface, Missions and Objectives

### gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.lootbox_system.base.utils.AwardsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AwardsManager__bonusesLayout", 
    "bonusesLayoutUpdate", 
    "composeBonuses", 
    "finalize", 
    "getIsVisible", 
    "getRarity", 
    "init", 
    "sortBonuses", 
    "sortMergeBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.AwardsManager.bonusesLayoutUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.AwardsManager.composeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.AwardsManager.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.AwardsManager.getIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.AwardsManager.getRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.AwardsManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.AwardsManager.sortBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.AwardsManager.sortMergeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.lootbox_system.base.utils.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.utils.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController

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

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.utils.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.LOOT_BOXES_OPEN_ANIMATION_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBoxesOpenAnimationEnabled

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Animation, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor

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

**Additional Topics:** Platform and System Integration, User Interface

### gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.lootbox_system.base.utils.NotificationPriorityLevel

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

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.lootbox_system.base.utils.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.NotificationPriorityLevel"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.lootbox_system.base.utils.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.utils.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.utils.REROLLABLE_BOX_OPEN_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.REROLL_STOP_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reroll_stop:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.RerollLootBoxProcessor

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

**Additional Topics:** Platform and System Integration, User Interface

### gui.lootbox_system.base.utils.RerollLootBoxProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.RerollLootBoxProcessor"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.lootbox_system.base.utils.RerollLootBoxProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.RerollLootBoxProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, User Interface, Missions and Objectives

### gui.lootbox_system.base.utils.RerollLootBoxProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.utils.RerollLootBoxProcessor"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.lootbox_system.base.utils.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils._getVehiclesForStylePreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Platform and System Integration, Vehicles

### gui.lootbox_system.base.utils._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.lootbox_system.base.utils._openRerollableBox

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils._pushOpeningErrorEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.lootbox_system.base.utils.acceptRerollableBoxRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.utils.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.lootbox_system.base.utils.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.utils.getInfoPageSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName, setting)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.lootbox_system.base.utils.getIntroVideoUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.getIsAnimationActive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.getIsShowIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.getIsStartFinishNotificationsVisible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.lootbox_system.base.utils.getLootboxStatisticsKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.getOpeningOptions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.getPreferredBox

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.getShopOverlayUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.lootbox_system.base.utils.getShopURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.lootbox_system.base.utils.getSystemSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setting)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.lootbox_system.base.utils.getTextResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Resources and Configuration

### gui.lootbox_system.base.utils.getVehicleForStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.utils.hasStopRerollToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.isCountryForShowingExternalLootList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.isShopVisible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.lootbox_system.base.utils.openBoxes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.openExternalLootList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.setIsAnimationActive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.utils.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.lootbox_system.base.utils - **IMPORTS** -> random (Runtime module namespace reference)
- gui.lootbox_system.base.utils - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.lootbox_system.base.utils.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.utils.RerollLootBoxProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.lootbox_system.base.utils.RerollLootBoxProcessor - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.RerollLootBoxProcessor._successHandler (Runtime class dictionary)
- gui.lootbox_system.base.utils.RerollLootBoxProcessor - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.RerollLootBoxProcessor._request (Runtime class dictionary)
- gui.lootbox_system.base.utils.RerollLootBoxProcessor - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.RerollLootBoxProcessor._errorHandler (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.lootbox_system.base.utils.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.lootbox_system.base.utils.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.lootbox_system.base.utils.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.utils.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.AwardsManager.finalize (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.AwardsManager.getRarity (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.AwardsManager.bonusesLayoutUpdate (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.AwardsManager.init (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.AwardsManager.sortMergeBonuses (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.AwardsManager.sortBonuses (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.AwardsManager.getIsVisible (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.AwardsManager.composeBonuses (Runtime class dictionary)
- gui.lootbox_system.base.utils - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.lootbox_system.base.utils.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.utils.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.lootbox_system.base.utils - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.lootbox_system.base.utils - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.lootbox_system.base.utils - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor._successHandler (Runtime class dictionary)
- gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor._request (Runtime class dictionary)
- gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor._errorHandler (Runtime class dictionary)
- gui.lootbox_system.base.utils.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.lootbox_system.base.utils.IItemsCache - **DECLARES_PROPERTY** -> gui.lootbox_system.base.utils.IItemsCache.waitForSync (Runtime property descriptor)
- gui.lootbox_system.base.utils.IItemsCache - **DECLARES_PROPERTY** -> gui.lootbox_system.base.utils.IItemsCache.items (Runtime property descriptor)
- gui.lootbox_system.base.utils.IItemsCache - **DECLARES_PROPERTY** -> gui.lootbox_system.base.utils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.lootbox_system.base.utils.IItemsCache - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.IItemsCache.update (Runtime class dictionary)
- gui.lootbox_system.base.utils.IItemsCache - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.IItemsCache.fini (Runtime class dictionary)
- gui.lootbox_system.base.utils.IItemsCache - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.IItemsCache.init (Runtime class dictionary)
- gui.lootbox_system.base.utils.IItemsCache - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.lootbox_system.base.utils - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor - **INHERITS** -> gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor (Runtime class __bases__)
- gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor._successHandler (Runtime class dictionary)
- gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor._errorHandler (Runtime class dictionary)
- gui.lootbox_system.base.utils - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.lootbox_system.base.utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.utils.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.lootbox_system.base.utils - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)